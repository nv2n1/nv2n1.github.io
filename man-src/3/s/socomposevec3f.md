---
title: "SoComposeVec3f(3)"
name: "socomposevec3f"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socomposevec3f/"
description: "SoComposeVec3f – composes 3D vectors from floating-point values"
---

<p>SoComposeVec3f – composes 3D vectors from floating-point values</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoComposeVec3f</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoCompose.h&gt;</code></pre><p>Inputs from class SoComposeVec3f:</p><p>SoMFFloat x SoMFFloat y SoMFFloat z</p><p>Outputs from class SoComposeVec3f:</p><p>(SoMFVec3f) vector</p><p>Methods from class SoComposeVec3f:</p><pre><code>SoComposeVec3f()</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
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
<p>This engine takes three floating-point inputs and composes a 3D vector.</p>
<p>The input fields can have multiple values, allowing the engine to compose several vectors in parallel. Some inputs may have more values than others. In such cases, the last value of the shorter inputs will be repeated as necessary.</p> <h2>INPUTS</h2><p><b>SoMFFloat	</b><b></b><b>x</b> <br/> <br/> The x component</p>
<p> <br/> <br/> <b>SoMFFloat	</b><b></b><b>y</b> <br/> <br/> The y component</p>
<p> <br/> <br/> <b>SoMFFloat	</b><b></b><b>z</b> <br/> <br/> The z component.</p>
 <h2>OUTPUTS</h2><p><b>(SoMFVec3f)	</b><b></b><b>vector</b><b></b> <br/> <br/> Vector composed of x, y, and z.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoComposeVec3f</b><b>()</b> <br/> <br/> Constructor</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>ComposeVec3f {</b>
x	0
y	0
z	0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoDecomposeVec3f, SoEngineOutput</b></p>
