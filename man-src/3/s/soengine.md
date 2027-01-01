---
title: "SoEngine(3)"
name: "soengine"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soengine/"
description: "SoEngine – base class for all engines"
---

<p>SoEngine – base class for all engines</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoEngine.h&gt;</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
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
<p><b>SoEngine</b> is the abstract base class for all engines. Engines are objects used for animation and behavior. They are lightweight objects that are connected between nodes, the clock, and other engines to form interesting behaviorial objects (e.g., a spinning windmill).</p>
<p>Engines are used to animate parts of a scene and/or to constrain one part of a scene in relation to some other part of the scene. An engine receives a number of input values, performs some operation on them, and then copies the results into one or more output fields. Both the inputs and the outputs can be connected to other fields or engines in the scene graph. When an engine's output values change, those new values are sent to any fields or engines connected to them.</p> <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns the type identifier for the SoEngine class.</p>
<p> <br/> <br/> <b>virtual int	</b><b></b><b>getOutputs</b><b>(SoEngineOutputList &amp;list) const</b> <br/> <br/> Returns a list of outputs in this engine. Use <b>getOutputName</b> to get the names of the outputs, and use <b>SoEngineOutput::getConnectionType</b> to determine their types.</p>
<p> <br/> <br/> <b>SoEngineOutput *	</b><b></b><b>getOutput</b><b>(const SbName &amp;outputName) const</b> <br/> <br/> Returns a pointer to the engine output with the given name. If no such output exists, NULL is returned.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>getOutputName</b><b>(const SoEngineOutput *output, SbName &amp;outputName) const</b> <br/> <br/> Returns (in <b>outputName</b>) the name of the engine output (<b>output</b>). Returns FALSE if the engine output is not contained within the engine instance.</p>
<p> <br/> <br/> <b>SoEngine *	</b><b></b><b>copy</b><b>() const</b> <br/> <br/> Creates and returns an exact copy of the engine. All connections to inputs are copied as is (without copying what's at the other end).</p>
<p> <br/> <br/> <b>static SoEngine *	</b><b></b><b>getByName</b><b>(const SbName &amp;name)</b> <br/> <br/> <b>static int	</b><b></b><b>getByName</b><b>(const SbName &amp;name, SoEngineList &amp;list)</b> <br/> <br/> Look up engine(s) by name.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<p>This is an abstract class. See the reference page of a derived class for the format and default values.</p> <h2>SEE ALSO</h2>
<p><b>SoBoolOperation, SoCalculator, SoComposeMatrix, SoComposeRotation, SoComposeRotationFromTo, SoComposeVec2f, SoComposeVec3f, SoComposeVec4f, SoComputeBoundingBox, SoConcatenate, SoCounter, SoDecomposeMatrix,</b> <b>SoDecomposeRotation, SoDecomposeVec2f, SoDecomposeVec3f, SoDecomposeVec4f, SoElapsedTime, SoGate, SoInterpolate, SoOnOff, SoOneShot, SoSelectOne, SoTimeCounter, SoTransformVec3f, SoTriggerAny</b></p>
