---
title: "SoPickStyle(3)"
name: "sopickstyle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sopickstyle/"
description: "SoPickStyle – picking style node"
---

<p>SoPickStyle – picking style node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoPickStyle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoPickStyle.h&gt;</code></pre><p>enum Style { SoPickStyle::SHAPE Points on the surfaces of shapes may be picked SoPickStyle::BOUNDING_BOX Points on the surfaces of 3D bounding boxes of shapes may be picked SoPickStyle::UNPICKABLE Subsequent objects are transparent to picks }</p><p>Fields from class SoPickStyle:</p><p>SoSFEnum style</p><p>Methods from class SoPickStyle:</p><pre><code>SoPickStyle()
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
<p>This node determines how subsequent geometry nodes in the scene graph are to be picked, as indicated by the <b>style</b> field.</p>
<p>Note that this is the only way to change the pick behavior of shapes; drawing style, complexity, and other rendering-related properties have no effect on picking.</p> <h2>FIELDS</h2><p><b>SoSFEnum	</b><b></b><b>style</b> <br/> <br/> Picking style.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoPickStyle</b><b>()</b> <br/> <br/> Creates a pick style node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoRayPickAction, SoCallbackAction</b> <br/> <br/> Sets the current pick style in the state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>PickStyle {</b>
style	SHAPE
}</pre> <h2>SEE ALSO</h2>
<p><b>SoComplexity, SoDrawStyle, SoRayPickAction</b></p>
