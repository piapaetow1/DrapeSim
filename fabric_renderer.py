from panda3d.core import (
    GeomVertexFormat, Geom, GeomNode, GeomVertexData, GeomTriangles, GeomVertexWriter,
    Vec3, Vec4, Material as PandaMaterial, CullFaceAttrib, TransparencyAttrib
)

class FabricRenderer:
    def __init__(self, render, area):
        self.render = render
        self.area = area
        
        # Main fabric geometry
        self.vdata = None
        self.geom = None
        self.nodepath = None
        
        # Thickness visualization
        self.thickness_vdata = None
        self.thickness_geom = None
        self.thickness_nodepath = None
        
        # Writers
        self.vertex_writer = None
        self.normal_writer = None
        self.texcoord_writer = None
        self.thickness_vertex_writer = None
        self.thickness_normal_writer = None
        self.thickness_texcoord_writer = None

    def build_geometry(self):
        """Build the main fabric geometry"""
        # Create vertex format with position, normal, and texture coordinates
        format = GeomVertexFormat.getV3n3t2()  # Position, Normal, Texture coordinates
        
        self.vdata = GeomVertexData('cloth', format, Geom.UHDynamic)
        self.vdata.setNumRows(len(self.area.masspoints))
        
        # Initialize writers
        self.vertex_writer = GeomVertexWriter(self.vdata, 'vertex')
        self.normal_writer = GeomVertexWriter(self.vdata, 'normal')
        self.texcoord_writer = GeomVertexWriter(self.vdata, 'texcoord')

        # Create triangles first
        triangles = GeomTriangles(Geom.UHStatic)
        rows = self.area.res_warp 
        cols = self.area.res_weft   

        for i in range(rows - 1):
            for j in range(cols - 1):
                a = i * cols + j
                b = a + 1
                c = (i + 1) * cols + j
                d = c + 1

                triangles.addVertices(a, b, d)
                triangles.addVertices(a, d, c)

        self.geom = Geom(self.vdata)
        self.geom.addPrimitive(triangles)

        # Create material for realistic fabric appearance
        material = PandaMaterial()
        material.setAmbient(Vec4(0.3, 0.3, 0.4, 1.0))  # Moderate ambient
        material.setDiffuse(Vec4(0.7, 0.7, 0.8, 1.0))  # Balanced diffuse
        material.setSpecular(Vec4(0.2, 0.2, 0.3, 1.0))  # Low specular for matte fabric
        material.setShininess(8.0)  # Low shininess for matte fabric
        material.setEmission(Vec4(0.0, 0.0, 0.0, 1.0))  # No emission

        node = GeomNode('cloth')
        node.addGeom(self.geom)
        self.nodepath = self.render.attachNewNode(node)
        self.nodepath.setMaterial(material)
        
        # Disable backface culling so fabric is visible from both sides
        self.nodepath.setTwoSided(True)
        self.nodepath.setAttrib(CullFaceAttrib.make(CullFaceAttrib.MCullNone))
        
        self.nodepath.show()
        
        # Create thickness visualization
        self.create_thickness_geometry()
        
        # Now update geometry with all writers initialized
        self.update_geometry()

    def create_thickness_geometry(self):
        """Create geometry to visualize fabric thickness"""
        # Get material thickness in meters
        thickness = self.area.material.thickness_m
        
        # Create a second layer slightly offset to show thickness
        format = GeomVertexFormat.getV3n3t2()
        self.thickness_vdata = GeomVertexData('cloth_thickness', format, Geom.UHDynamic)
        self.thickness_vdata.setNumRows(len(self.area.masspoints))
        
        # Initialize writers for thickness layer
        self.thickness_vertex_writer = GeomVertexWriter(self.thickness_vdata, 'vertex')
        self.thickness_normal_writer = GeomVertexWriter(self.thickness_vdata, 'normal')
        self.thickness_texcoord_writer = GeomVertexWriter(self.thickness_vdata, 'texcoord')
        
        # Create triangles for thickness (same as main fabric)
        triangles = GeomTriangles(Geom.UHStatic)
        rows = self.area.res_warp 
        cols = self.area.res_weft   

        for i in range(rows - 1):
            for j in range(cols - 1):
                a = i * cols + j
                b = a + 1
                c = (i + 1) * cols + j
                d = c + 1

                triangles.addVertices(a, b, d)
                triangles.addVertices(a, d, c)

        self.thickness_geom = Geom(self.thickness_vdata)
        self.thickness_geom.addPrimitive(triangles)

        # Create material for thickness (slightly different color)
        thickness_material = PandaMaterial()
        thickness_material.setAmbient(Vec4(0.2, 0.2, 0.3, 0.7))  # Semi-transparent
        thickness_material.setDiffuse(Vec4(0.6, 0.6, 0.7, 0.7))  # Slightly darker
        thickness_material.setSpecular(Vec4(0.2, 0.2, 0.3, 0.7))
        thickness_material.setShininess(8.0)
        thickness_material.setEmission(Vec4(0.0, 0.0, 0.0, 1.0))

        thickness_node = GeomNode('cloth_thickness')
        thickness_node.addGeom(self.thickness_geom)
        self.thickness_nodepath = self.render.attachNewNode(thickness_node)
        self.thickness_nodepath.setMaterial(thickness_material)
        
        # Make thickness layer semi-transparent
        self.thickness_nodepath.setTransparency(TransparencyAttrib.MAlpha)
        self.thickness_nodepath.setTwoSided(True)
        self.thickness_nodepath.setAttrib(CullFaceAttrib.make(CullFaceAttrib.MCullNone))
        
        self.thickness_nodepath.show()

    def update_geometry(self):
        """Update vertex positions, normals, and texture coordinates"""
        # Update vertex positions for main fabric
        for i, mp in enumerate(self.area.masspoints):
            self.vertex_writer.setRow(i)
            self.vertex_writer.setData3(mp.pos)
        
        # Update thickness layer positions (offset by thickness)
        if hasattr(self, 'thickness_vertex_writer') and self.thickness_vertex_writer is not None:
            thickness = self.area.material.thickness_m * 0.1  # Scale down thickness for visibility
            for i, mp in enumerate(self.area.masspoints):
                self.thickness_vertex_writer.setRow(i)
                # Simple offset in Z direction for now
                offset_pos = mp.pos + Vec3(0, 0, thickness)
                self.thickness_vertex_writer.setData3(offset_pos)
        
        # Calculate and update normals
        self.calculate_normals()
        
        # Update texture coordinates
        rows = self.area.res_warp
        cols = self.area.res_weft
        for i in range(rows):
            for j in range(cols):
                idx = i * cols + j
                self.texcoord_writer.setRow(idx)
                u = j / (cols - 1) if cols > 1 else 0
                v = i / (rows - 1) if rows > 1 else 0
                self.texcoord_writer.setData2(u, v)
                
                # Update thickness layer texture coordinates
                if hasattr(self, 'thickness_texcoord_writer') and self.thickness_texcoord_writer is not None:
                    self.thickness_texcoord_writer.setRow(idx)
                    self.thickness_texcoord_writer.setData2(u, v)

    def calculate_normals(self):
        """Calculate vertex normals for smooth shading"""
        rows = self.area.res_warp
        cols = self.area.res_weft
        
        # Initialize normal accumulators
        normals = [Vec3(0, 0, 0) for _ in range(len(self.area.masspoints))]
        
        # Calculate face normals and accumulate at vertices
        for i in range(rows - 1):
            for j in range(cols - 1):
                # Get vertex indices for the quad
                a = i * cols + j
                b = a + 1
                c = (i + 1) * cols + j
                d = c + 1
                
                # Get positions
                pos_a = self.area.masspoints[a].pos
                pos_b = self.area.masspoints[b].pos
                pos_c = self.area.masspoints[c].pos
                pos_d = self.area.masspoints[d].pos
                
                # Calculate normals for both triangles
                # Triangle 1: a, b, d
                edge1 = pos_b - pos_a
                edge2 = pos_d - pos_a
                normal1 = edge1.cross(edge2)
                if normal1.length() > 0.001:  # Avoid very small normals
                    normal1.normalize()
                    normals[a] += normal1
                    normals[b] += normal1
                    normals[d] += normal1
                
                # Triangle 2: a, d, c
                edge1 = pos_d - pos_a
                edge2 = pos_c - pos_a
                normal2 = edge1.cross(edge2)
                if normal2.length() > 0.001:  # Avoid very small normals
                    normal2.normalize()
                    normals[a] += normal2
                    normals[d] += normal2
                    normals[c] += normal2
        
        # Normalize accumulated normals and write to vertex data
        for i, normal in enumerate(normals):
            if normal.length() > 0.001:
                normal.normalize()
            else:
                normal = Vec3(0, 0, 1)  # Default upward normal
            self.normal_writer.setRow(i)
            self.normal_writer.setData3(normal)
