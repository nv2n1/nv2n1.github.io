---
title: "SoSurroundScale(3)"
name: "sosurroundscale"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosurroundscale/"
description: "SoSurroundScale – transformation node that adjusts the current matrix so a default cube will surround other objects"
---

<p>SoSurroundScale – transformation node that adjusts the current matrix so a default cube will surround other objects</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTransformation &gt; SoSurroundScale</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoSurroundScale.h&gt;</code></pre><p>Fields from class SoSurroundScale:</p><p>SoSFInt32 numNodesUpToContainer SoSFInt32 numNodesUpToReset</p><p>Methods from class SoSurroundScale:</p><pre><code>SoSurroundScale()
void invalidate()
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
<p>When traversed by an action, this node appends a transformation to the current transformation matrix so that a default size cube will surround the objects specified by its fields. Transform manipulators, such as <b>SoHandleBoxManip</b>, use these nodes to make themselves surround other objects.</p>
<p>This node only recalculates after the <b>invalidate()</b> method has been called. Otherwise it uses a saved scale and translation.</p>
<p>When calculating what to surround, the <b>SoSurroundScale</b> looks at the current path in the action and at its own field values. Then <b>SoSurroundScale</b> applies an <b>SoGetBoundingBoxAction</b> to the node that is <b>numNodesUpToContainer</b> nodes above it on the path. <b>SoSurroundScale</b> also tells the action to reset the bounding box upon traversal of the node located <b>numNodesUpToReset</b> nodes above it in the path. The <b>SoSurroundScale</b> then appends a translation and scale to the current transformation so that a default size <b>SoCube</b> will translate and scale to fit this bounding box.</p>
<p>For example, when an <b>SoHandleBoxManip</b> wants to surround the objects it is going to move, the scene graph will look something like this:</p>
<pre><b></b><b></b>
<b>                 RootNode</b>
<b>       -------------------------</b>
<b>       |                        |</b>
<b>     handleBoxManip        movingStuff</b>
<b>       |</b>
<b>     handleBoxDragger</b>
<b>       |</b>
<b>     separator</b>
<b>      -----------------------------------</b>
<b>      |            |                     |</b>
<b>    motionMatrix  surroundScale      cubeGeom</b>
<b></b></pre><p><br/>
The <b>SoHandleBoxDragger</b> wants to transform the <i>cubeGeom</i> so that it surrounds the <i>movingStuff</i>. So it sets the <i>surroundScale</i> fields to:</p><pre>
     <b>numNodesUpToContainer</b> = 4;
     <b>numNodesUpToReset</b> = 3;
</pre><p><br/>
The <b>SoBoundingBoxAction</b> will then be applied to <i>RootNode</i>, with a reset after traversing the <b>SoHandleBoxManip</b>. So the <b>SoSurroundScale</b> will surround the objects below <i>separator</i>, and to the right of <i>handleBoxManip</i>, producing the desired effect.</p><h2>FIELDS</h2><p><b>SoSFInt32	</b><b></b><b>numNodesUpToContainer</b> <br/> <br/> When traversed by an action, if surroundScale needs to calculate a new box, surroundScale looks at the current path in the action. It travels up this path a distance of <b>numNodesUpToContainer</b> and applies an <b>SoGetBoundingBoxAction</b> to the node that it finds there.</p>
<p> <br/> <br/> <b>SoSFInt32	</b><b></b><b>numNodesUpToReset</b> <br/> <br/> Before applying the <b>SoGetBoundingBoxAction</b> (see the <b>numNodesUpToContainer</b> field aove) the surroundScale node travels up the path a distance of <b>numNodesUpToReset</b> and tells the action to reset the bounding box upon traversal of that node.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoSurroundScale</b><b>()</b> <br/> <br/> Creates a surround scale node with default settings.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>invalidate</b><b>()</b> <br/> <br/> If you call this, then next time an action is applied the node will re-calculate it's cached translation and scale values.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoRayPickAction</b> <br/> <br/> Accumulates scaling and translation transformations into the current transformation.</p>
<p> <br/> <b>SoGetMatrixAction</b> <br/> <br/> Returns the matrix corresponding to the scaling and translation.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>SurroundScale {</b>
numNodesUpToContainer	0
numNodesUpToReset	0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoTransformation, SoTransformManip, SoCenterballDragger, SoCenterballManip, SoHandleBoxDragger, SoHandleBoxManip, SoJackDragger, SoJackManip, SoTabBoxDragger, SoTabBoxManip, SoTrackballDragger, SoTrackballManip,</b> <b>SoTransformBoxDragger, SoTransformBoxManip</b></p>
