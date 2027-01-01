---
title: "SoScale(3)"
name: "soscale"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soscale/"
description: "SoScale – node representing a 3D geometric scaling"
---

<p>SoScale – node representing a 3D geometric scaling</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTransformation &gt; SoScale</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoScale.h&gt;</code></pre><p>Fields from class SoScale:</p><p>SoSFVec3f scaleFactor</p><p>Methods from class SoScale:</p><pre><code>SoScale()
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
<p>This node defines a 3D scaling about the origin. If the components of the scaling vector are not all the same, this produces a non-uniform scale.</p> <h2>FIELDS</h2><p><b>SoSFVec3f	</b><b></b><b>scaleFactor</b> <br/> <br/> The scaling factors in the x, y, and z dimensions. Non-positive values may cause undesirable results.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoScale</b><b>()</b> <br/> <br/> Creates a scale node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoRayPickAction</b> <br/> <br/> Accumulates scaling transformation into the current transformation.</p>
<p> <br/> <b>SoGetMatrixAction</b> <br/> <br/> Returns the matrix corresponding to the scaling.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Scale {</b>
scaleFactor	1 1 1
}</pre> <h2>SEE ALSO</h2>
<p><b>SoTransform, SoUnits</b></p>
