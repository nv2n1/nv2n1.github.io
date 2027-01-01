---
title: "SoNurbsSurface(3)"
name: "sonurbssurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sonurbssurface/"
description: "SoNurbsSurface – NURBS surface shape node"
---

<p>SoNurbsSurface – NURBS surface shape node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoShape &gt; SoNurbsSurface</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoNurbsSurface.h&gt;</code></pre><p>Fields from class SoNurbsSurface:</p><p>SoSFInt32 numUControlPoints SoSFInt32 numVControlPoints SoSFInt32 numSControlPoints SoSFInt32 numTControlPoints SoMFFloat uKnotVector SoMFFloat vKnotVector SoMFFloat sKnotVector SoMFFloat tKnotVector</p><p>Methods from class SoNurbsSurface:</p><pre><code>SoNurbsSurface()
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
<p>This shape node represents a NURBS surface based on the node's knot vectors and on control points constructed from the current coordinates. The current coordinates are used in row-major order (the V direction corresponds to the rows). The number of coordinates used is determined by the <b>numUControlPoints</b> and <b>numVControlPoints</b> fields. The <b>uKnotVector</b> and <b>vKnotVector</b> fields contain floating point arrays of non-decreasing values.</p>
<p>The order of the surface in the U and V directions is defined as the number of knots minus the number of control points in the particular direction. The largest order allowed for a NURBS surface is 8.</p>
<p>The control points of the NURBS surface are transformed by the current cumulative transformation. The surface is drawn with the current light model and drawing style. The coordinates, normals, and texture coordinates of a surface are generated, so you cannot bind explicit normals or texture coordinates to a NURBS surface. The first material in the state is applied to the entire surface.</p>
<p>The surface is trimmed according to the currently defined profile's curves.</p>
<p>When default texture coordinates are applied to a NURBS surface, the edges of the texture square are stretched to fit the surface. The axes of the texture are called S and T; S is horizontal and T is vertical. The axes of the NURBS surface are called U and V; U is horizontal and V is vertical. You can also define texture coordinates explicitly with the S,T location point, the knot vectors, and the current texture coordinates.</p>
<p>The approximation of the surface by polygons is affected by the current complexity value.</p> <h2>FIELDS</h2><p><b>SoSFInt32	</b><b></b><b>numUControlPoints</b> <br/> <br/> <b>SoSFInt32	</b><b></b><b>numVControlPoints</b> <br/> <br/> Number of control points in the U and V directions.</p>
<p> <br/> <br/> <b>SoSFInt32	</b><b></b><b>numSControlPoints</b> <br/> <br/> <b>SoSFInt32	</b><b></b><b>numTControlPoints</b> <br/> <br/> Number of control points in the S and T directions.</p>
<p> <br/> <br/> <b>SoMFFloat	</b><b></b><b>uKnotVector</b> <br/> <br/> <b>SoMFFloat	</b><b></b><b>vKnotVector</b> <br/> <br/> The knot vectors in the U and V directions.</p>
<p> <br/> <br/> <b>SoMFFloat	</b><b></b><b>sKnotVector</b> <br/> <br/> <b>SoMFFloat	</b><b></b><b>tKnotVector</b> <br/> <br/> The knot vectors in the S and T directions.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoNurbsSurface</b><b>()</b> <br/> <br/> Creates a NURBS surface node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Draws the surface based on the current coordinates, material, and so on.</p>
<p> <br/> <b>SoRayPickAction</b> <br/> <br/> Picks the surface based on the current coordinates and transformation.</p>
<p> <br/> <b>SoGetBoundingBoxAction</b> <br/> <br/> Computes the bounding box that encloses all control points of the surface with the current transformation applied to them. Sets the center to the average of the control points.</p>
<p> <br/> <b>SoCallbackAction</b> <br/> <br/> If any triangle callbacks are registered with the action, they will be invoked for each successive triangle approximating the surface.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>NurbsSurface {</b>
numUControlPoints	0
numVControlPoints	0
numSControlPoints	0
numTControlPoints	0
uKnotVector	0
vKnotVector	0
sKnotVector	0
tKnotVector	0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoIndexedNurbsSurface, SoNurbsCurve, SoProfile</b></p>
