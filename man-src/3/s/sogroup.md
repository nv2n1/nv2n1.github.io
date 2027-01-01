---
title: "SoGroup(3)"
name: "sogroup"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sogroup/"
description: "SoGroup – base class for all group nodes"
---

<p>SoGroup – base class for all group nodes</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoGroup</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoGroup.h&gt;</code></pre><p>Methods from class SoGroup:</p><pre><code>SoGroup()
SoGroup(int nChildren)
void addChild(SoNode *child)
void insertChild(SoNode *child, int newChildIndex)
SoNode * getChild(int index) const
int findChild(const SoNode *child) const
int getNumChildren() const
void removeChild(int index)
void removeChild(SoNode *child)
void removeAllChildren()
void replaceChild(int index, SoNode *newChild)
void replaceChild(SoNode *oldChild, SoNode *newChild)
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
<p>This node defines the base class for all group nodes. <b>SoGroup</b> is a node that contains an ordered list of child nodes. The ordering of the child nodes represents the traversal order for all operations (for example, rendering, picking, and so on). This node is simply a container for the child nodes and does not alter the traversal state in any way. During traversal, state accumulated for a child is passed on to each successive child and then to the parents of the group (<b>SoGroup</b> does not push or pop traversal state as <b>SoSeparator</b> does).</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoGroup</b><b>()</b> <br/> <br/> Creates an empty group node.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoGroup</b><b>(int nChildren)</b> <br/> <br/> Constructor that takes approximate number of children. Space is allocated for pointers to the children, but the group does not contain any actual child nodes.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>addChild</b><b>(SoNode *child)</b> <br/> <br/> Adds a child as last one in group.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>insertChild</b><b>(SoNode *child, int newChildIndex)</b> <br/> <br/> Adds a child so that it becomes the one with the given index.</p>
<p> <br/> <br/> <b>SoNode *	</b><b></b><b>getChild</b><b>(int index) const</b> <br/> <br/> Returns pointer to child node with the given index.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>findChild</b><b>(const SoNode *child) const</b> <br/> <br/> Finds index of given child within group. Returns -1 if not found.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>getNumChildren</b><b>() const</b> <br/> <br/> Returns number of children.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>removeChild</b><b>(int index)</b> <br/> <br/> Removes child with given index from group.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>removeChild</b><b>(SoNode *child)</b> <br/> <br/> Removes first instance of given child from group.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>removeAllChildren</b><b>()</b> <br/> <br/> Removes all children from group.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>replaceChild</b><b>(int index, SoNode *newChild)</b> <br/> <br/> Replaces child with given index with new child.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>replaceChild</b><b>(SoNode *oldChild, SoNode *newChild)</b> <br/> <br/> Replaces first instance of given child with new child.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoHandleEventAction, SoRayPickAction</b> <br/> <br/> Traverses each child in order.</p>
<p> <br/> <b>SoGetMatrixAction</b> <br/> <br/> Does nothing unless the group is in the middle of the path chain the action is being applied to. If so, the children up to and including the next node in the chain are traversed.</p>
<p> <br/> <b>SoSearchAction</b> <br/> <br/> If searching for group nodes, compares with this group. Otherwise, continues to search children.</p>
<p> <br/> <b>SoWriteAction</b> <br/> <br/> Writes out the group node. This method also deals with any field data associated with the group node. As a result, this method is used for most subclasses of <b>SoGroup</b> as well.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Group {</b>
<b>}</b></pre> <h2>SEE ALSO</h2>
<p><b>SoArray, SoLevelOfDetail, SoMultipleCopy, SoPathSwitch, SoSeparator, SoSwitch</b></p>
