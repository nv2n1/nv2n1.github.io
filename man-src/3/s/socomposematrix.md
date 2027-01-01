---
title: "SoComposeMatrix(3)"
name: "socomposematrix"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socomposematrix/"
description: "SoComposeMatrix – composes a transformation matrix"
---

<p>SoComposeMatrix – composes a transformation matrix</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoComposeMatrix</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoCompose.h&gt;</code></pre><p>Inputs from class SoComposeMatrix:</p><p>SoMFVec3f translation SoMFRotation rotation SoMFVec3f scaleFactor SoMFRotation scaleOrientation SoMFVec3f center</p><p>Outputs from class SoComposeMatrix:</p><p>(SoMFMatrix) matrix</p><p>Methods from class SoComposeMatrix:</p><pre><code>SoComposeMatrix()</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
virtual int getOutputs(SoEngineOutputList &amp;list) const
SoEngineOutput * getOutput(const SbName &amp;outputName) const
SbBool getOutputName(const SoEngineOutput *output, SbName &amp;outputName) const
SoEngine * copy() const
static SoEngine * getByName(const SbName &amp;name)
static int getByName(const SbName &amp;name, SoEngineList &amp;list)</code></pre><p>Methods from class SoFieldContainer:</p><pre><code>void setToDefaults()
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
<p>This engine has inputs that specify values for translation, rotation, scale, and center of transformation. As output, it produces a transformation matrix that transforms objects into the space specified by the scale, rotation, and translation inputs (in that order).</p>
<p>The input fields can have multiple values, allowing the engine to compose several matrices in parallel. Some inputs may have more values than others. In such cases, the last value of the shorter inputs will be repeated as necessary.</p> <h2>INPUTS</h2><p><b>SoMFVec3f	</b><b></b><b>translation</b> <br/> <br/> Translation in x, y, and z.</p>
<p> <br/> <br/> <b>SoMFRotation	</b><b></b><b>rotation</b> <br/> <br/> Rotation.</p>
<p> <br/> <br/> <b>SoMFVec3f	</b><b></b><b>scaleFactor</b> <br/> <br/> Scale factors in x, y, and z.</p>
<p> <br/> <br/> <b>SoMFRotation	</b><b></b><b>scaleOrientation</b> <br/> <br/> Rotational space for scaling.</p>
<p> <br/> <br/> <b>SoMFVec3f	</b><b></b><b>center</b> <br/> <br/> Center point for scaling and rotating.</p>
 <h2>OUTPUTS</h2><p><b>(SoMFMatrix)	</b><b></b><b>matrix</b><b></b> <br/> <br/> Transformation matrix that transforms from object space into the space specified by the inputs.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoComposeMatrix</b><b>()</b> <br/> <br/> Constructor</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>ComposeMatrix {</b>
translation	0 0 0
rotation	0 0 1  0
scaleFactor	1 1 1
scaleOrientation	0 0 1  0
center	0 0 0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoDecomposeMatrix, SoEngineOutput</b></p>
