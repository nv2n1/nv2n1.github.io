---
title: "SoNurbsCurve(3)"
name: "sonurbscurve"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sonurbscurve/"
description: "SoNurbsCurve – NURBS curve shape node"
---

<p>SoNurbsCurve – NURBS curve shape node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoShape &gt; SoNurbsCurve</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoNurbsCurve.h&gt;</code></pre><p>Fields from class SoNurbsCurve:</p><p>SoSFInt32 numControlPoints SoMFFloat knotVector</p><p>Methods from class SoNurbsCurve:</p><pre><code>SoNurbsCurve()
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
<p>This class represents a NURBS curve, based on the knot vector and the control points that you specify. The <b>knotVector</b> field specifies a floating-point array of values; the values are the coordinates of the knot points in the curve, and you must enter them in non-decreasing order. The curve will use the first <b>numControlPoints</b> values in the current coordinates as control points.</p>
<p>If you specify <i>n</i> knots, you can specify up to <i>n-8</i> control points. The number of knots minus the number of control points is known as the order of the curve. A NURBS curve can have an order of up to 8.</p>
<p>The control points of the curve are transformed by the current transformation matrix. The curve is drawn with the current lighting model and drawing style (drawing style <b>FILLED</b> is treated as <b>LINES</b>). The coordinates, normals, and texture coordinates of a NURBS curve are generated, so you cannot bind explicit normals or texture coordinates to a NURBS curve.</p>
<p>The approximation of the curve by line segments is affected by the current complexity value.</p> <h2>FIELDS</h2><p><b>SoSFInt32	</b><b></b><b>numControlPoints</b> <br/> <br/> Number of control points.</p>
<p> <br/> <br/> <b>SoMFFloat	</b><b></b><b>knotVector</b> <br/> <br/> The knot vector.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoNurbsCurve</b><b>()</b> <br/> <br/> Creates a NURBS curve node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Draws the curve based on the current coordinates, material, and so on.</p>
<p> <br/> <b>SoRayPickAction</b> <br/> <br/> Picks the curve based on the current coordinates and transformation.</p>
<p> <br/> <b>SoGetBoundingBoxAction</b> <br/> <br/> Computes the bounding box that encloses all control points of the curve with the current transformation applied to them. Sets the center to the average of the control points.</p>
<p> <br/> <b>SoCallbackAction</b> <br/> <br/> If any line segment callbacks are registered with the action, they will be invoked for each successive segment approximating the curve.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>NurbsCurve {</b>
numControlPoints	0
knotVector	0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoIndexedNurbsCurve, SoNurbsSurface</b></p>
