---
title: "SoRotationXYZ(3)"
name: "sorotationxyz"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sorotationxyz/"
description: "SoRotationXYZ – node representing a 3D rotation about the x-, y-, or z-axis"
---

<p>SoRotationXYZ – node representing a 3D rotation about the x-, y-, or z-axis</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTransformation &gt; SoRotationXYZ</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoRotationXYZ.h&gt;</code></pre><p>enum Axis { SoRotationXYZ::X The x-axis SoRotationXYZ::Y The y-axis SoRotationXYZ::Z The z-axis }</p><p>Fields from class SoRotationXYZ:</p><p>SoSFEnum axis SoSFFloat angle</p><p>Methods from class SoRotationXYZ:</p><pre><code>SoRotationXYZ()
SbRotation getRotation() const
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
<p>This node defines a 3D rotation about one of the three principal axes. The rotation is accumulated into the current transformation, which is applied to subsequent shapes.</p> <h2>FIELDS</h2><p><b>SoSFEnum	</b><b></b><b>axis</b> <br/> <br/> Rotation axis.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>angle</b> <br/> <br/> Rotation angle (in radians), using the right-hand rule.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoRotationXYZ</b><b>()</b> <br/> <br/> Creates a rotation node with default settings.</p>
<p> <br/> <br/> <b>SbRotation	</b><b></b><b>getRotation</b><b>() const</b> <br/> <br/> Returns an <b>SbRotation</b> equivalent to the specified rotation.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoRayPickAction</b> <br/> <br/> Accumulates rotation transformation into the current transformation.</p>
<p> <br/> <b>SoGetMatrixAction</b> <br/> <br/> Returns the matrix corresponding to the rotation.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>RotationXYZ {</b>
axis	X
angle	0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoRotation, SoTransform</b></p>
