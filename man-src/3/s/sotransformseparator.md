---
title: "SoTransformSeparator(3)"
name: "sotransformseparator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotransformseparator/"
description: "SoTransformSeparator – group node that saves and restores transformation state"
---

<p>SoTransformSeparator – group node that saves and restores transformation state</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoGroup &gt; SoTransformSeparator</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoTransformSeparator.h&gt;</code></pre><p>Methods from class SoTransformSeparator:</p><pre><code>SoTransformSeparator()
SoTransformSeparator(int nChildren)
static SoType getClassTypeId()</code></pre><p>Methods from class SoGroup:</p><pre><code>void addChild(SoNode *child)
void insertChild(SoNode *child, int newChildIndex)
SoNode * getChild(int index) const
int findChild(const SoNode *child) const
int getNumChildren() const
void removeChild(int index)
void removeChild(SoNode *child)
void removeAllChildren()
void replaceChild(int index, SoNode *newChild)
void replaceChild(SoNode *oldChild, SoNode *newChild)</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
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
<p>This group node is similar to the <b>SoSeparator</b> node in that it saves state before traversing its children and restores it afterwards. However, it saves only the current transformation; all other state is left as is. This node can be useful for positioning a camera, since the transformations to the camera will not affect the rest of the scene, even through the camera will view the scene. Similarly, this node can be used to isolate transformations to light sources or other objects.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoTransformSeparator</b><b>()</b> <br/> <br/> Creates a transform separator node with default settings.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoTransformSeparator</b><b>(int nChildren)</b> <br/> <br/> Constructor that takes approximate number of children.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoGetMatrixAction, SoRayPickAction</b> <br/> <br/> Saves the current transformation state, traverses all children, and restores the previous transformation state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>TransformSeparator {</b>
<b>}</b></pre> <h2>SEE ALSO</h2>
<p><b>SoResetTransform, SoTransformation</b></p>
