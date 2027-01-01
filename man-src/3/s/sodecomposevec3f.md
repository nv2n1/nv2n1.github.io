---
title: "SoDecomposeVec3f(3)"
name: "sodecomposevec3f"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sodecomposevec3f/"
description: "SoDecomposeVec3f – decomposes 3D vectors into floating-point values"
---

<p>SoDecomposeVec3f – decomposes 3D vectors into floating-point values</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoDecomposeVec3f</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoCompose.h&gt;</code></pre><p>Inputs from class SoDecomposeVec3f:</p><p>SoMFVec3f vector</p><p>Outputs from class SoDecomposeVec3f:</p><p>(SoMFFloat) x (SoMFFloat) y (SoMFFloat) z</p><p>Methods from class SoDecomposeVec3f:</p><pre><code>SoDecomposeVec3f()</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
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
<p>This engine takes as input a 3D vector, and decomposes it into three single floating-point values.</p>
<p>The input can have multiple values, allowing the engine to decompose several vectors in parallel.</p> <h2>INPUTS</h2><p><b>SoMFVec3f	</b><b></b><b>vector</b> <br/> <br/> Vector to be decomposed.</p>
 <h2>OUTPUTS</h2><p><b>(SoMFFloat)	</b><b></b><b>x</b><b></b> <br/> <br/> First component of the vector.</p>
<p> <br/> <br/> <b>(SoMFFloat)	</b><b></b><b>y</b><b></b> <br/> <br/> Second component of the vector.</p>
<p> <br/> <br/> <b>(SoMFFloat)	</b><b></b><b>z</b><b></b> <br/> <br/> Third component of the vector.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoDecomposeVec3f</b><b>()</b> <br/> <br/> Constructor</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>DecomposeVec3f {</b>
vector	0 0 0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoComposeVec3f, SoEngineOutput</b></p>
