---
title: "SoShapeHints(3)"
name: "soshapehints"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soshapehints/"
description: "SoShapeHints – node that provides hints about shapes"
---

<p>SoShapeHints – node that provides hints about shapes</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoShapeHints</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoShapeHints.h&gt;</code></pre><p>enum VertexOrdering { SoShapeHints::UNKNOWN_ORDERING Ordering of vertices is unknown SoShapeHints::CLOCKWISE Face vertices are ordered clockwise (from the outside) SoShapeHints::COUNTERCLOCKWISE Face vertices are ordered counterclockwise (from the outside) }</p><p>enum ShapeType { SoShapeHints::UNKNOWN_SHAPE_TYPE Nothing is known about the shape SoShapeHints::SOLID The shape encloses a volume }</p><p>enum FaceType { SoShapeHints::UNKNOWN_FACE_TYPE Nothing is known about faces SoShapeHints::CONVEX All faces are convex }</p><p>Fields from class SoShapeHints:</p><p>SoSFEnum vertexOrdering SoSFEnum shapeType SoSFEnum faceType SoSFFloat creaseAngle</p><p>Methods from class SoShapeHints:</p><pre><code>SoShapeHints()
static SoType getClassTypeId()</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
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
<p>By default, Inventor assumes very little about the shapes it renders. You can use the <b>SoShapeHints</b> node to indicate that vertex-based shapes (those derived from <b>SoVertexShape</b>) are solid, contain ordered vertices, or contain convex faces. For fastest rendering, specify SOLID, COUNTERCLOCKWISE, CONVEX shapes.</p>
<p>These hints allow Inventor to optimize certain rendering features. Optimizations that may be performed include enabling back-face culling and disabling two-sided lighting. For example, if an object is solid and has ordered vertices, Inventor turns on backface culling and turns off two-sided lighting. If the object is not solid but has ordered vertices, it turns off backface culling and turns on two-sided lighting. In all other cases, both backface culling and two-sided lighting are off.</p>
<p>The <b>SoShapeHints</b> node also affects how default normals are generated. When a node derived from <b>SoVertexShape</b> has to generate default normals, it uses the <b>creaseAngle</b> field to determine which edges should be smooth-shaded and which ones should have a sharp crease. The crease angle is the angle between surface normals on adjacent polygons. For example, a crease angle of .5 radians means that an edge between two adjacent polygonal faces will be smooth shaded if the normals to the two faces form an angle that is less than .5 radians (about 30 degrees). Otherwise, it will be faceted. Normal generation is fastest when the creaseAngle is 0 (the default), producing one normal per facet. A creaseAngle of pi produces one averaged normal per vertex.</p> <h2>FIELDS</h2><p><b>SoSFEnum	</b><b></b><b>vertexOrdering</b> <br/> <br/> Indicates how the vertices of faces are ordered. <b>CLOCKWISE</b> ordering means that the vertices of each face form a clockwise loop around the face, when viewed from the outside (the side toward which the normal points).</p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>shapeType</b> <br/> <br/> Indicates whether the shape is known to enclose a volume (<b>SOLID</b>) or not. If the inside (the side away from the surface normal) of any part of the shape is visible, the shape is not solid.</p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>faceType</b> <br/> <br/> Indicates whether each face is convex. Because the penalty for non-convex faces is very steep (faces must be triangulated expensively), the default assumes all faces are convex. Therefore, shapes with concave faces may not be displayed correctly unless this hint is set to <b>UNKNOWN_FACE_TYPE</b>.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>creaseAngle</b> <br/> <br/> Indicates the minimum angle (in radians) between two adjacent face normals required to form a sharp crease at the edge when default normals are computed and used.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoShapeHints</b><b>()</b> <br/> <br/> Creates a shape hints node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoRayPickAction, SoGetBoundingBoxAction</b> <br/> <br/> Sets the state to contain the hints; sets up optimizations based on the hints.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>ShapeHints {</b>
vertexOrdering	UNKNOWN_ORDERING
shapeType	UNKNOWN_SHAPE_TYPE
faceType	CONVEX
creaseAngle	0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoVertexShape</b></p>
