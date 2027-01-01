---
title: "SoIndexedNurbsSurface(3)"
name: "soindexednurbssurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soindexednurbssurface/"
description: "SoIndexedNurbsSurface – indexed NURBS surface shape node"
---

<p>SoIndexedNurbsSurface – indexed NURBS surface shape node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoShape &gt; SoIndexedNurbsSurface</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoIndexedNurbsSurface.h&gt;</code></pre><p>Fields from class SoIndexedNurbsSurface:</p><p>SoSFInt32 numUControlPoints SoSFInt32 numVControlPoints SoMFInt32 coordIndex SoMFFloat uKnotVector SoMFFloat vKnotVector SoSFInt32 numSControlPoints SoSFInt32 numTControlPoints SoMFInt32 textureCoordIndex SoMFFloat sKnotVector SoMFFloat tKnotVector</p><p>Methods from class SoIndexedNurbsSurface:</p><pre><code>SoIndexedNurbsSurface()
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
<p>This shape node represents a NURBS surface based on the knot vectors and the control points that you specify. The <b>uKnotVector</b> and <b>vKnotVector</b> fields specify floating-point arrays of values; the values are the coordinates of the knot points in the surface, and you must enter them in non-decreasing order. The <b>numUControlPoints</b> and <b>numVControlPoints</b> fields specify the number of control points the surface will have in the U and V parametric directions, and will use the current coordinates that are indexed from the <b>coordIndex</b> field.</p>
<p>You can get a surface of minimum order (2) in the U or V directions by specifying two more knots than control points in that direction and having at least two control points in that direction. This surface would appear creased in one direction.</p>
<p>You can get a surface of maximum order (8) in the U or V directions by specifying eight more knots than control points in that direction and having at least eight control points in that direction.</p>
<p>The control points of the NURBS surface are transformed by the current cumulative transformation. The surface is drawn with the current light model and drawing style. The coordinates, normals, and texture coordinates of a surface are generated, so you cannot bind explicit normals or texture coordinates to a NURBS surface. The first material in the state is applied to the entire surface.</p>
<p>The surface is trimmed according to the currently defined profiles curves.</p>
<p>When default texture coordinates are applied to a NURBS surface, the edges of the texture square are stretched to fit the surface. The axes of the texture are called S and T; S is horizontal and T is vertical. The axes of the NURBS surface are called U and V; U is horizontal and V is vertical. You can also define texture coordinates explicitly with the S,T location point, the knot vectors, and the current texture coordinates.</p> <h2>FIELDS</h2><p><b>SoSFInt32	</b><b></b><b>numUControlPoints</b> <br/> <br/> <b>SoSFInt32	</b><b></b><b>numVControlPoints</b> <br/> <br/> Number of control points in the U and V directions.</p>
<p> <br/> <br/> <b>SoMFInt32	</b><b></b><b>coordIndex</b> <br/> <br/> Coordinate indices.</p>
<p> <br/> <br/> <b>SoMFFloat	</b><b></b><b>uKnotVector</b> <br/> <br/> <b>SoMFFloat	</b><b></b><b>vKnotVector</b> <br/> <br/> The knot vectors in the U and V directions.</p>
<p> <br/> <br/> <b>SoSFInt32	</b><b></b><b>numSControlPoints</b> <br/> <br/> <b>SoSFInt32	</b><b></b><b>numTControlPoints</b> <br/> <br/> Number of control points in the S and T directions.</p>
<p> <br/> <br/> <b>SoMFInt32	</b><b></b><b>textureCoordIndex</b> <br/> <br/> Texture coordinate indices.</p>
<p> <br/> <br/> <b>SoMFFloat	</b><b></b><b>sKnotVector</b> <br/> <br/> <b>SoMFFloat	</b><b></b><b>tKnotVector</b> <br/> <br/> The knot vectors in the S and T directions.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoIndexedNurbsSurface</b><b>()</b> <br/> <br/> Creates an indexed NURBS surface node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Draws the surface based on the current coordinates, material, and so on.</p>
<p> <br/> <b>SoRayPickAction</b> <br/> <br/> Picks the surface based on the current coordinates and transformation.</p>
<p> <br/> <b>SoGetBoundingBoxAction</b> <br/> <br/> Computes the bounding box that encloses all control points of the surface with the current transformation applied to them. Sets the center to the average of the control points.</p>
<p> <br/> <b>SoCallbackAction</b> <br/> <br/> If any triangle callbacks are registered with the action, they will be invoked for each successive triangle approximating the surface.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>IndexedNurbsSurface {</b>
numUControlPoints	0
numVControlPoints	0
numSControlPoints	0
numTControlPoints	0
coordIndex	0
uKnotVector	0
vKnotVector	0
sKnotVector	0
tKnotVector	0
textureCoordIndex	-1
}</pre> <h2>SEE ALSO</h2>
<p><b>SoIndexedNurbsCurve, SoNurbsSurface, SoProfile</b></p>
