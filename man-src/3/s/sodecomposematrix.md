---
title: "SoDecomposeMatrix(3)"
name: "sodecomposematrix"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sodecomposematrix/"
description: "SoDecomposeMatrix – decomposes transformation matrices into values for translation, rotation, and scale"
---

<p>SoDecomposeMatrix – decomposes transformation matrices into values for translation, rotation, and scale</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoDecomposeMatrix</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoCompose.h&gt;</code></pre><p>Inputs from class SoDecomposeMatrix:</p><p>SoMFMatrix matrix SoMFVec3f center</p><p>Outputs from class SoDecomposeMatrix:</p><p>(SoMFVec3f) translation (SoMFRotation) rotation (SoMFVec3f) scaleFactor (SoMFRotation) scaleOrientation</p><p>Methods from class SoDecomposeMatrix:</p><pre><code>SoDecomposeMatrix()</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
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
<p>This engine takes as input a transformation matrix and a center of transformation. As output the engine produces the translation, rotation and scale values derived from the matrix.</p>
<p>The input fields can have multiple values, allowing the engine to decompose several matrices in parallel. One of the inputs may have more values than the other. In that case, the last value of the shorter input will be repeated as necessary.</p> <h2>INPUTS</h2><p><b>SoMFMatrix	</b><b></b><b>matrix</b> <br/> <br/> The 4x4 transformation matrix.</p>
<p> <br/> <br/> <b>SoMFVec3f	</b><b></b><b>center</b> <br/> <br/> The center of transformations.</p>
 <h2>OUTPUTS</h2><p><b>(SoMFVec3f)	</b><b></b><b>translation</b><b></b> <br/> <br/> Derived translation in x, y, and z.</p>
<p> <br/> <br/> <b>(SoMFRotation)	</b><b></b><b>rotation</b><b></b> <br/> <br/> Derived rotation.</p>
<p> <br/> <br/> <b>(SoMFVec3f)	</b><b></b><b>scaleFactor</b><b></b> <br/> <br/> Derived scale values in x, y, and z.</p>
<p> <br/> <br/> <b>(SoMFRotation)	</b><b></b><b>scaleOrientation</b><b></b> <br/> <br/> Derived rotational space for scaling.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoDecomposeMatrix</b><b>()</b> <br/> <br/> Constructor</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>DecomposeMatrix {</b>
matrix	1 0 0 0
	0 1 0 0
	0 0 1 0
	0 0 0 1
center	0 0 0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoComposeMatrix, SoEngineOutput</b></p>
