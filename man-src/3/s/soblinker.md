---
title: "SoBlinker(3)"
name: "soblinker"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soblinker/"
description: "SoBlinker – animated cycling switch node"
---

<p>SoBlinker – animated cycling switch node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoGroup &gt; SoSwitch &gt; SoBlinker</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoBlinker.h&gt;</code></pre><p>Fields from class SoBlinker:</p><p>SoSFFloat speed SoSFBool on</p><p>Fields from class SoSwitch:</p><p>SoSFInt32 whichChild</p><p>Methods from class SoBlinker:</p><pre><code>SoBlinker()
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
<p>The <b>SoBlinker</b> class is derived from <b>SoSwitch</b>, so it selects one of its children to traverse. Using engines connected to the <b>realTime</b> global field, the <b>whichChild</b> field is animated over time. If the node has only one child, <b>whichChild</b> toggles between <b>SO_SWITCH_NONE</b> and 0, causing the child to be switched on and off repeatedly. If the node has more than one child, they are cycled through continuously.</p> <h2>FIELDS</h2><p><b>SoSFFloat	</b><b></b><b>speed</b> <br/> <br/> Defines the speed of the blinker, in cycles per second.</p>
<p> <br/> <br/> <b>SoSFBool	</b><b></b><b>on</b> <br/> <br/> Allows applications to enable or disable the blinking easily.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoBlinker</b><b>()</b> <br/> <br/> Creates a blinker node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoGetMatrixAction, SoHandleEventAction, SoRayPickAction, SoSearchAction</b> <br/> <br/> Same as for <b>SoSwitch</b>.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Blinker {</b>
whichChild	-1
speed	1
on	TRUE
}</pre>
