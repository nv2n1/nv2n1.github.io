---
title: "SoSwitch(3)"
name: "soswitch"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soswitch/"
description: "SoSwitch – group node that traverse one chosen child"
---

<p>SoSwitch – group node that traverse one chosen child</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoGroup &gt; SoSwitch</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoSwitch.h&gt;</code></pre><p>Fields from class SoSwitch:</p><p>SoSFInt32 whichChild</p><p>Methods from class SoSwitch:</p><pre><code>SoSwitch()
SoSwitch(int nChildren)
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
<p>This group node usually traverses only one or none of its children. It implements an operation similar to the <b>switch</b> statement in C. One can use this node to switch on and off the effects of some properties or to switch between different properties.</p>
<p>The <b>whichChild</b> field specifies the index of the child to traverse, where the first child has index 0.</p>
<p>A value of <b>SO_SWITCH_NONE</b> (-1, the default) means do not traverse any children. A value of <b>SO_SWITCH_INHERIT</b> (-2) allows the index to be inherited from a previously-encountered <b>SoSwitch</b> node or from certain other nodes (such as <b>SoArray</b> or <b>SoMultipleCopy</b>) that set the switch value. A value of <b>SO_SWITCH_ALL</b> (-3) traverses all children, making the switch behave exactly like a regular <b>SoGroup</b>.</p> <h2>FIELDS</h2><p><b>SoSFInt32	</b><b></b><b>whichChild</b> <br/> <br/> Index of the child to traverse, or one of <b>SO_SWITCH_NONE</b>, <b>SO_SWITCH_INHERIT</b>, or <b>SO_SWITCH_ALL</b>.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoSwitch</b><b>()</b> <br/> <br/> Creates a switch node with default settings.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoSwitch</b><b>(int nChildren)</b> <br/> <br/> Constructor that takes approximate number of children.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoGetMatrixAction, SoHandleEventAction, SoRayPickAction</b> <br/> <br/> Traverses the chosen child or children.</p>
<p> <br/> <b>SoSearchAction</b> <br/> <br/> If the action's Searching-All flag is set, always traverses all children. Otherwise, traverses just the chosen child or children.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Switch {</b>
whichChild	-1
}</pre> <h2>SEE ALSO</h2>
<p><b>SoArray, SoLevelOfDetail, SoMultipleCopy, SoPathSwitch</b></p>
