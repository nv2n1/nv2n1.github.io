---
title: "SoComposeRotationFromTo(3)"
name: "socomposerotationfromto"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socomposerotationfromto/"
description: "SoComposeRotationFromTo – composes a rotation that rotates from one vector into another"
---

<p>SoComposeRotationFromTo – composes a rotation that rotates from one vector into another</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoComposeRotationFromTo</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoCompose.h&gt;</code></pre><p>Inputs from class SoComposeRotationFromTo:</p><p>SoMFVec3f from SoMFVec3f to</p><p>Outputs from class SoComposeRotationFromTo:</p><p>(SoMFRotation) rotation</p><p>Methods from class SoComposeRotationFromTo:</p><pre><code>SoComposeRotationFromTo()</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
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
<p>This engine takes two inputs, representing a vector before and after a rotation has been applied. As output, it produces the rotation value that would cause the first vector to transform into the other.</p>
<p>The input fields can have multiple values, allowing the engine to compose several rotations in parallel. Some inputs may have more values than others. In such cases, the last value of the shorter inputs will be repeated as necessary.</p> <h2>INPUTS</h2><p><b>SoMFVec3f	</b><b></b><b>from</b> <br/> <br/> Vector before the rotation.</p>
<p> <br/> <br/> <b>SoMFVec3f	</b><b></b><b>to</b> <br/> <br/> Vector after the rotation.</p>
 <h2>OUTPUTS</h2><p><b>(SoMFRotation)	</b><b></b><b>rotation</b><b></b> <br/> <br/> A rotation that transforms one vector into another.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoComposeRotationFromTo</b><b>()</b> <br/> <br/> Constructor</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>ComposeRotationFromTo {</b>
from	0 0 1
to	0 0 1
}</pre> <h2>SEE ALSO</h2>
<p><b>SoComposeRotation, SoDecomposeRotationFromTo, SoEngineOutput</b></p>
