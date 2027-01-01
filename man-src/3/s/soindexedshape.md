---
title: "SoIndexedShape(3)"
name: "soindexedshape"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soindexedshape/"
description: "SoIndexedShape – abstract base class for all indexed vertex-based shapes"
---

<p>SoIndexedShape – abstract base class for all indexed vertex-based shapes</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoShape &gt; SoVertexShape &gt; SoIndexedShape</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoIndexedShape.h&gt;</code></pre><p>Fields from class SoIndexedShape:</p><p>SoMFInt32 coordIndex SoMFInt32 materialIndex SoMFInt32 normalIndex SoMFInt32 textureCoordIndex</p><p>Fields from class SoVertexShape:</p><p>SoSFNode vertexProperty</p><p>Methods from class SoIndexedShape:</p><pre><code>static SoType getClassTypeId()</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
SbBool isOverride() const
SoNode * copy(SbBool copyConnections = FALSE) const
virtual SbBool affectsState() const
static SoNode * getByName(const SbName &amp;name)
static int getByName(const SbName &amp;name, SoNodeList &amp;list)</code></pre><p>Methods from class SoFieldContainer:</p><pre><code>void setToDefaults()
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
<p>This node is the abstract base class for all vertex-based shapes that are constructed from indices, including <b>SoIndexedFaceSet</b>, <b>SoIndexedTriangleStripSet</b>, and <b>SoIndexedLineSet</b>. <b>SoIndexedShape</b> defines fields that are used in all of its subclasses.</p>
<p>All subclasses of <b>SoNonIndexedShape</b> construct objects by using the coordinates specified by the <b>vertexProperty</b> field (from <b>SoVertexShape</b>), or the current inherited coordinates. The <b>coordIndex</b> field defined by this class contains the indices into the current coordinates of the vertices of the shape. These indices are also used for materials, normals, or texture coordinates when the appropriate binding is <b>PER_VERTEX_INDEXED</b>.</p>
<p>Material and normal bindings are interpreted as follows for each subclass:</p>
<pre><b>OVERALL</b>		One material for the entire shape.
<b>PER_PART</b>		Specific to the subclass.
<b>PER_PART_INDEXED</b>	Same as <b>PER_PART</b>, using indices from the
			<b>materialIndex</b> or <b>normalIndex</b> field.
<b>PER_FACE</b>		Specific to the subclass.
<b>PER_FACE_INDEXED</b>	Same as <b>PER_FACE</b>, using indices from the
			<b>materialIndex</b> or <b>normalIndex</b> field.
<b>PER_VERTEX</b>		One material per vertex.
<b>PER_VERTEX_INDEXED</b>	One material per vertex, using indices from the
			<b>materialIndex</b> or <b>normalIndex</b> field.
</pre>
<p>When any <b>_INDEXED</b> binding is used for materials or normals, the <b>materialIndex</b> or <b>normalIndex</b> field is used to determine the indices for the materials or normals. If this field contains a single value of -1 (the default), the coordinate indices from the <b>coordIndex</b> field are used as well for materials or normals. When the binding is <b>PER_VERTEX_INDEXED</b>, indices in these fields that correspond to negative indices in <b>coordIndex</b> are skipped; for other index bindings all the values in the fields are used, in order.</p>
<p>Explicit texture coordinates (as defined by <b>SoTextureCoordinate2</b>) may be bound to vertices of an indexed shape consecutively (if the texture coordinate binding is <b>PER_VERTEX</b>) or by using the indices in the <b>textureCoordIndex</b> field (if the binding is <b>PER_VERTEX_INDEXED</b>). As with all vertex-based shapes, if there is a current texture but no texture coordinates are specified, a default texture coordinate mapping is calculated using the bounding box of the shape.</p>
<p>Be sure that the indices contained in the <b>coordIndex</b>, <b>materialIndex</b>, <b>normalIndex</b>, and <b>textureCoordIndex</b> fields are valid with respect to the current state, or errors will occur.</p> <h2>FIELDS</h2><p><b>SoMFInt32	</b><b></b><b>coordIndex</b> <br/> <br/> The indices of the coordinates that the shape uses as its vertices. The coordinates connect to form faces, lines, or other shapes. Each subclass defines special negative indices to use to indicate separation between faces, lines, and so on.</p>
<p> <br/> <br/> <b>SoMFInt32	</b><b></b><b>materialIndex</b> <br/> <br/> <b>SoMFInt32	</b><b></b><b>normalIndex</b> <br/> <br/> <b>SoMFInt32	</b><b></b><b>textureCoordIndex</b> <br/> <br/> The indices of the materials, normals, and texture coordinates that are used for the shape. These fields are used only when the appropriate binding is one of the <b>_INDEXED</b> bindings. By default, the values of these fields indicate that the coordinate indices should be used for materials, normals, or texture coordinates as well.</p>
 <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<p>This is an abstract class. See the reference page of a derived class for the format and default values.</p> <h2>SEE ALSO</h2>
<p><b>SoIndexedFaceSet, SoIndexedLineSet, SoIndexedTriangleStripSet, SoMaterialBinding, SoNonIndexedShape, SoNormalBinding, SoShapeHints, SoTextureCoordinateBinding</b></p>
