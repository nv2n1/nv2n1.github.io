---
title: "SoVertexProperty(3)"
name: "sovertexproperty"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sovertexproperty/"
description: "SoVertexProperty – vertex property node"
---

<p>SoVertexProperty – vertex property node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoVertexProperty</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoVertexProperty.h&gt;</code></pre><p>enum Binding { SoVertexProperty::OVERALL Whole object has same material/normal SoVertexProperty::PER_PART One material/normal for each part of object SoVertexProperty::PER_PART_INDEXED One material/normal for each part, indexed SoVertexProperty::PER_FACE One material/normal for each face of object SoVertexProperty::PER_FACE_INDEXED One material/normal for each face, indexed SoVertexProperty::PER_VERTEX One material/normal for each vertex of object SoVertexProperty::PER_VERTEX_INDEXED One material/normal for each vertex, indexed }</p><p>Fields from class SoVertexProperty:</p><p>SoMFVec3f vertex SoMFVec3f normal SoMFUInt32 orderedRGBA SoMFVec2f texCoord SoSFEnum normalBinding SoSFEnum materialBinding</p><p>Methods from class SoVertexProperty:</p><pre><code>SoVertexProperty()</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
SbBool isOverride() const
SoNode * copy(SbBool copyConnections = FALSE) const
virtual SbBool affectsState() const
static SoNode * getByName(const SbName &amp;name)
static int getByName(const SbName &amp;name, SoNodeList &amp;list)
static SoType getClassTypeId()</code></pre><p>Methods from class SoFieldContainer:</p><pre><code>void setToDefaults()
SbBool hasDefaultValues() const
SbBool fieldsAreEqual(const SoFieldContainer *fc) const
void copyFieldValues(const SoFieldContainer *fc, SbBool copyConnections = FALSE)
SbBool set(const char *fieldDataString)
void get(SbString &amp;fieldDataString)
virtual int getFields(SoFieldList &amp;resultList) const
virtual SoField * getField(const SbName &amp;fieldName) const
SbBool getFieldName(const SoField *field, SbName &amp;fieldName) const
SbBool isNotifyEnabled() const
SbBool enableNotify(SbBool flag)</code></pre><p>Methods from class SoBase:</p><p>void ref() void unref() const void unrefNoDelete() const void touch() virtual SoType getTypeId() const SbBool isOfType(SoType type) const virtual void setName(const SbName &amp;name) virtual SbName getName() const</p><h2>DESCRIPTION</h2>
<p>This property node may be used to efficiently specify coordinates, normals, texture coordinates, colors, transparency values, material binding and normal binding for vertex-based shapes, i.e., shapes of class <b>SoVertexShape</b>. An <b>SoVertexProperty</b> node can be used as a child of a group node in a scene graph, in which case the properties it specifies are inherited by subsequent shape nodes in the graph. It can also be directly referenced as the <b>VertexProperty</b> <b>SoSFField</b> of a vertex-based shape, bypassing scene graph inheritance.</p>
<p>When directly referenced by a <b>VertexProperty</b> <b>SoSFField</b> of a vertex-based shape, the <b>SoVertexProperty</b> node is the most efficient way of specifying vertex-based shapes. Use of the directly referenced <b>SoVertexProperty</b> node results in significantly faster scene rendering than scene graph inheritance of vertex properties, provided all required vertex properties are specified in the <b>SoVertexProperty</b> node.</p>
<p>Because the class <b>SoVertexProperty</b> is derived from <b>SoNode</b>, a vertex property node can be inserted as a child node in a scene graph. When inserted as a node in a scene graph, the <b>SoVertexProperty</b> node is traversed as any other property node and the properties it specifies are inherited by subsequent shape nodes in the scene graph. It specifies the current material and normal bindings, and can be used to specify the current 3D coordinates, the current normals, the current texture coordinates, the current diffuse colors, and the current transparencies.</p>
<p>All multiple-valued fields in the <b>SoVertexProperty</b> node are optional. If a field is not present (i.e. if it has 0 values), then shapes that require the missing information are required to obtain it from the current traversal state. However, users are cautioned that, for optimal performance, the vertex property node should be referenced as the <b>VertexProperty</b> field of an <b>SoVertexShape</b>, and should specify in its fields all values required to render that shape.</p>
<p>The various fields in a vertex property node can be used in place of corresponding fields in other property nodes, as follows: The <b>vertex</b> field contains 3D coordinates, as in the <b>point</b> field of an <b>SoCoordinate3</b> node. The <b>normal</b> field contains normal vectors, as in the <b>vector</b> field of the <b>SoNormal</b> node. The <b>orderedRGBA</b> field contains packed colors in the hexadecimal format <b>0xrrggbbaa</b>, where <b>rr</b> is the red value (between 00 and 0xFF hex) <b>gg</b> is the green value (between 00 and 0xFF hex) <b>bb</b> is the blue value (between 00 and 0xFF hex) <b>aa</b> is the alpha value (between 00 = transparent and 0xFF = opaque). The packed colors are equivalent to an <b>SoPackedColor</b> node, and provide values for both diffuse color and transparency. The <b>texCoord</b> field replaces the <b>point</b> field of the <b>SoTextureCoordinate2</b> node.</p>
<p>If the transparency type is <b>SoGLRenderAction::SCREEN_DOOR</b>, only the first transparency value will be used. With other transparency types, multiple transparencies will be used.</p>
<p>The <b>materialBinding</b> field replaces the <b>value</b> field of the <b>SoMaterialBinding</b> node. The <b>materialBinding</b> field in a directly referenced <b>SoVertexProperty</b> node has no effect unless there is a nonempty <b>orderedRGBA</b> field, in which case the material binding specifies the assignment of diffuse colors and alpha values to the shape. The <b>materialBinding</b> field can take as value any of the material bindings supported by Inventor.</p>
<p>The <b>normalBinding</b> field replaces the <b>value</b> field of the <b>SoNormalBinding</b> node. The <b>normalBinding</b> field of a directly referenced <b>SoVertexProperty</b> node has no effect unless there is a nonempty <b>normal</b> field, in which case the normal binding specifies the assignment of normal vectors to the shape. The value of the <b>normalBinding</b> field can be any of the normal bindings supported by Inventor.</p> <h2>FIELDS</h2><p><b>SoMFVec3f	</b><b></b><b>vertex</b> <br/> <br/> vertex coordinate(s).</p>
<p> <br/> <br/> <b>SoMFVec3f	</b><b></b><b>normal</b> <br/> <br/> normal vector(s).</p>
<p> <br/> <br/> <b>SoMFUInt32	</b><b></b><b>orderedRGBA</b> <br/> <br/> packed color(s), including transparencies.</p>
<p> <br/> <br/> <b>SoMFVec2f	</b><b></b><b>texCoord</b> <br/> <br/> texture coordinate(s).</p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>normalBinding</b> <br/> <br/> normal binding.</p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>materialBinding</b> <br/> <br/> material binding.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoVertexProperty</b><b>()</b> <br/> <br/> Creates an SoVertexProperty node with default settings.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoPickAction</b> <br/> <br/> When traversed in a scene graph, sets coordinates, normals, texture coordinates, diffuse colors, transparency, normal binding and material binding in current traversal state. If not traversed, has no effect on current traversal state associated with action. The normalBinding field has no effect if there are no normals. The materialBinding has no effect if there are no packed colors.</p>
<p> <br/> <b>SoGetBoundingBoxAction</b> <br/> <br/> When traversed in a scene graph, sets coordinates in current traversal state. If not traversed, has no effect on current traversal state associated with action.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>VertexProperty {</b>
vertex	[  ]
normal	[  ]
texCoord	[  ]
orderedRGBA	[  ]
materialBinding	OVERALL
normalBinding	PER_VERTEX_INDEXED
}</pre> <h2>SEE ALSO</h2>
<p><b>SoIndexedTriangleStripSet SoIndexedFaceSet SoIndexedLineSet SoTriangleStripSet SoLineSet SoFaceSet SoPointSet SoQuadMesh SoVertexShape SoIndexedShape SoNonindexedShape</b></p>
