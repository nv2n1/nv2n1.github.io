---
title: "SoComputeBoundingBox(3)"
name: "socomputeboundingbox"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socomputeboundingbox/"
description: "SoComputeBoundingBox – computes the bounding box and center of a scene graph"
---

<p>SoComputeBoundingBox – computes the bounding box and center of a scene graph</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoComputeBoundingBox</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoComputeBoundingBox.h&gt;</code></pre><p>Inputs from class SoComputeBoundingBox:</p><p>SoSFNode node SoSFPath path</p><p>Outputs from class SoComputeBoundingBox:</p><p>(SoSFVec3f) min (SoSFVec3f) max (SoSFVec3f) boxCenter (SoSFVec3f) objectCenter</p><p>Methods from class SoComputeBoundingBox:</p><pre><code>SoComputeBoundingBox()
void setViewportRegion(const SbViewportRegion &amp;vpReg);
const SbViewportRegion &amp; getViewportRegion();</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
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
<p>This engine computes the bounding box and center of a scene graph. The scene graph can be defined by a path or by a root node.</p>
<p>If the <b>path</b> input is not NULL, the bounding box of the graph defined by the path will be computed. If <b>path</b> is NULL, but the <b>node</b> input is not NULL, the bounding box is computed on the graph rooted by the node. By default, the two inputs are NULL. If both the inputs are NULL, the outputs are disabled.</p>
<p>The engine uses a default viewport region. If the graph includes screen-based objects (such as <b>SoText2</b>) you can call <b>setViewportRegion() </b> on the engine instance to set up the correct viewport region to use.</p> <h2>INPUTS</h2><p><b>SoSFNode	</b><b></b><b>node</b> <br/> <br/> Defines the graph for which the bounding box is computed.</p>
<p> <br/> <br/> <b>SoSFPath	</b><b></b><b>path</b> <br/> <br/> Alternatively, defines the graph for which the bounding box is computed.</p>
 <h2>OUTPUTS</h2><p><b>(SoSFVec3f)	</b><b></b><b>min</b><b></b> <br/> <br/> Minimum point of the computed bounding box.</p>
<p> <br/> <br/> <b>(SoSFVec3f)	</b><b></b><b>max</b><b></b> <br/> <br/> Maximum point of the computed bounding box.</p>
<p> <br/> <br/> <b>(SoSFVec3f)	</b><b></b><b>boxCenter</b><b></b> <br/> <br/> Center of the computed bounding box.</p>
<p> <br/> <br/> <b>(SoSFVec3f)	</b><b></b><b>objectCenter</b><b></b> <br/> <br/> Center of the objects in the graph.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoComputeBoundingBox</b><b>()</b> <br/> <br/> Constructor</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setViewportRegion</b><b>(const SbViewportRegion &amp;vpReg);</b> <br/> <br/> Sets the viewport region to use for the bounding box computation.</p>
<p> <br/> <br/> <b>const SbViewportRegion &amp;	</b><b></b><b>getViewportRegion</b><b>();</b> <br/> <br/> Returns the viewport region to use for the bounding box computation.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>ComputeBoundingBox {</b>
node	NULL
path	NULL
}</pre> <h2>SEE ALSO</h2>
<p><b>SoEngineOutput, SoGetBoundingBoxAction, SbBox3f</b></p>
