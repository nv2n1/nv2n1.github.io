---
title: "SoTransformVec3f(3)"
name: "sotransformvec3f"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotransformvec3f/"
description: "SoTransformVec3f – transforms a 3D vector by a 4x4 matrix"
---

<p>SoTransformVec3f – transforms a 3D vector by a 4x4 matrix</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoTransformVec3f</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoTransformVec3f.h&gt;</code></pre><p>Inputs from class SoTransformVec3f:</p><p>SoMFVec3f vector SoMFMatrix matrix</p><p>Outputs from class SoTransformVec3f:</p><p>(SoMFVec3f) point (SoMFVec3f) direction (SoMFVec3f) normalDirection</p><p>Methods from class SoTransformVec3f:</p><pre><code>SoTransformVec3f()</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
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
<p>This engine takes as input a three dimensional floating-point vector and a transformation matrix. The vector is assumed to be a row vector.</p>
<p>The engine multiplies the vector by the matrix and returns the result in the output <b>point</b>. The output <b>direction</b> contains the result when the matrix multiplication assumes the vector is a direction, and therefore ignores the translation part of the matrix. The output <b>normalDirection</b> contains the normalized <b>direction</b></p> <h2>INPUTS</h2><p><b>SoMFVec3f	</b><b></b><b>vector</b> <br/> <br/> Input row vector.</p>
<p> <br/> <br/> <b>SoMFMatrix	</b><b></b><b>matrix</b> <br/> <br/> Input transformation matrix.</p>
 <h2>OUTPUTS</h2><p><b>(SoMFVec3f)	</b><b></b><b>point</b><b></b> <br/> <br/> Vector transformed by matrix.</p>
<p> <br/> <br/> <b>(SoMFVec3f)	</b><b></b><b>direction</b><b></b> <br/> <br/> Vector transformed by matrix, ignoring translation.</p>
<p> <br/> <br/> <b>(SoMFVec3f)	</b><b></b><b>normalDirection</b><b></b> <br/> <br/> Normalized direction.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoTransformVec3f</b><b>()</b> <br/> <br/> Constructor</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>TransformVec3f {</b>
vector	0 0 0
matrix	1 0 0 0
	0 1 0 0
	0 0 1 0
	0 0 0 1
}</pre> <h2>SEE ALSO</h2>
<p><b>SoEngineOutput</b></p>
