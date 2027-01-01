---
title: "SoMatrixTransform(3)"
name: "somatrixtransform"
section: "3"
letter: "s"
url: "/docs/linux/man/3-somatrixtransform/"
description: "SoMatrixTransform – node that specifies a 3D geometric transformation as a matrix"
---

<p>SoMatrixTransform – node that specifies a 3D geometric transformation as a matrix</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTransformation &gt; SoMatrixTransform</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoMatrixTransform.h&gt;</code></pre><p>Fields from class SoMatrixTransform:</p><p>SoSFMatrix matrix</p><p>Methods from class SoMatrixTransform:</p><pre><code>SoMatrixTransform()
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
<p>This node defines a geometric 3D transformation with a single <b>SbMatrix</b>. Note that some matrices (such as singular ones) may result in errors in bounding boxes, picking, and lighting.</p> <h2>FIELDS</h2><p><b>SoSFMatrix	</b><b></b><b>matrix</b> <br/> <br/> Transformation matrix.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoMatrixTransform</b><b>()</b> <br/> <br/> Creates a matrix transformation node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoRayPickAction</b> <br/> <br/> Concatenates matrix given in the <b>matrix</b> field with the current transformation matrix.</p>
<p> <br/> <b>SoGetMatrixAction</b> <br/> <br/> Returns transformation matrix specified in the <b>matrix</b> field.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>MatrixTransform {</b>
matrix	1 0 0 0
	0 1 0 0
	0 0 1 0
	0 0 0 1
}</pre> <h2>SEE ALSO</h2>
<p><b>SoTransform, SoMultipleCopy</b></p>
