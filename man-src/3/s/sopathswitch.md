---
title: "SoPathSwitch(3)"
name: "sopathswitch"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sopathswitch/"
description: "SoPathSwitch – group node that traverses only when traversed along a given path"
---

<p>SoPathSwitch – group node that traverses only when traversed along a given path</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoGroup &gt; SoPathSwitch</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoPathSwitch.h&gt;</code></pre><p>Fields from class SoPathSwitch:</p><p>SoSFPath path</p><p>Methods from class SoPathSwitch:</p><pre><code>SoPathSwitch()
SoPathSwitch(int nChildren)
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
<p><b>SoPathSwitch</b> is a group node that traverses its children only if the current traversal path matches the <b>SoPath</b> in the <b>path</b> field. This can be used, for example, to affect only one instance of a subgraph. The <b>path</b> field contains the path up to (but not including) the <b>SoPathSwitch</b>. The path need not go all the way back to the root; if it does not, then only the number of ancestors that are in the path are compared to see if the children should be traversed. A NULL path means that the children are never traversed.</p> <h2>FIELDS</h2><p><b>SoSFPath	</b><b></b><b>path</b> <br/> <br/> The path that must match the current traversal path.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoPathSwitch</b><b>()</b> <br/> <br/> Creates a path switch node with default settings.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoPathSwitch</b><b>(int nChildren)</b> <br/> <br/> Constructor that takes approximate number of children.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoRayPickAction, SoHandleEventAction</b> <br/> <br/> Traverses the children if the paths match.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>PathSwitch {</b>
path	NULL
}</pre> <h2>SEE ALSO</h2>
<p><b>SoPath, SoSwitch</b></p>
