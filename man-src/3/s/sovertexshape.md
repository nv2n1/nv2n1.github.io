---
title: "SoVertexShape(3)"
name: "sovertexshape"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sovertexshape/"
description: "SoVertexShape – abstract base class for all vertex-based shape nodes"
---

<p>SoVertexShape – abstract base class for all vertex-based shape nodes</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoShape &gt; SoVertexShape</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoVertexShape.h&gt;</code></pre><p>Fields from class SoVertexShape:</p><p>SoSFNode vertexProperty</p><p>Methods from class SoVertexShape:</p><pre><code>static SoType getClassTypeId()</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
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
<p>This node is the abstract base class for all vertex-based shape (geometry) nodes. It is used as a repository for convenience functions for subclasses and to provide a type identifier to make it easy to determine whether a shape is vertex-based. It contains one public field, the <b>SoVertexProperty</b> field.</p>
<p>All subclasses of this node draw objects constructed from vertices. If the vertexProperty field is non-null and there are coordinates in the associated vertex property node, then those coordinates are used. Otherwise the objects are drawn using the current coordinates in the state. The coordinates of the shape are transformed by the current transformation matrix and are drawn with the current light model and drawing style.</p>
<p>Subclasses that construct polygons from vertices may not render or pick correctly if any of their polygons are self-intersecting or non-planar.</p>
<p>All vertex shape subclasses use the bounding box of the shape to determine default texture coordinates. The longest dimension of the bounding box defines the S coordinates, and the next longest defines the T coordinates. The value of the S coordinate ranges from 0 to 1, from one end of the bounding box to the other. The T coordinate ranges between 0 and the ratio of the second greatest dimension of the bounding box to the greatest dimension.</p>
<p>When a vertex-based shape is picked with an <b>SoRayPickAction</b>, a detail is always returned. If the shape is composed of faces (such as <b>SoFaceSet</b> or <b>SoTriangleStripSet</b>), an <b>SoFaceDetail</b> is returned. If the shape is composed of line segments (such as <b>SoLineSet</b>), an <b>SoLineDetail</b> is returned. If the shape is composed of points (such as <b>SoPointSet</b>), an <b>SoPointDetail</b> is returned. Note that the type of detail returned is not affected by the current drawing style.</p>
<p>Similarly, each class of vertex-based shape invokes appropriate callbacks if those callbacks are registered with the <b>SoCallbackAction</b>. Shapes made of faces invoke triangle callbacks for each generated triangle. (Faces may be triangulated to create these triangles.) Shapes made of line segments invoke line segment callbacks for each segment, and shapes made of points invoke point callbacks.</p>
<p>The subclass <b>SoIndexedShape</b> is a base class for vertex-based shapes that index into the current set of coordinates. The subclass <b>SoNonIndexedShape</b> is a base class for vertex-based shapes that use the current coordinates in order.</p> <h2>FIELDS</h2><p><b>SoSFNode	</b><b></b><b>vertexProperty</b> <br/> <br/> vertex property node.</p>
 <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<p>This is an abstract class. See the reference page of a derived class for the format and default values.</p> <h2>SEE ALSO</h2>
<p><b>SoIndexedShape, SoNonIndexedShape, SoVertexProperty</b></p>
