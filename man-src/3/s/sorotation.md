---
title: "SoRotation(3)"
name: "sorotation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sorotation/"
description: "SoRotation – node representing a 3D rotation about an arbitrary axis"
---

<p>SoRotation – node representing a 3D rotation about an arbitrary axis</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTransformation &gt; SoRotation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoRotation.h&gt;</code></pre><p>Fields from class SoRotation:</p><p>SoSFRotation rotation</p><p>Methods from class SoRotation:</p><pre><code>SoRotation()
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
<p>This node defines a 3D rotation about an arbitrary axis through the origin. The rotation is accumulated into the current transformation, which is applied to subsequent shapes. The <b>rotation</b> field provides a variety of methods for specifying the rotation.</p> <h2>FIELDS</h2><p><b>SoSFRotation	</b><b></b><b>rotation</b> <br/> <br/> Rotation specification.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoRotation</b><b>()</b> <br/> <br/> Creates a rotation node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoRayPickAction</b> <br/> <br/> Accumulates rotation transformation into the current transformation.</p>
<p> <br/> <b>SoGetMatrixAction</b> <br/> <br/> Returns the matrix corresponding to the rotation.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Rotation {</b>
rotation	0 0 1  0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoRotationXYZ, SoTransform</b></p>
