---
title: "SoNode(3)"
name: "sonode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sonode/"
description: "SoNode – abstract base class for all database nodes"
---

<p>SoNode – abstract base class for all database nodes</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoNode.h&gt;</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
SbBool isOverride() const
SoNode * copy(SbBool copyConnections = FALSE) const
virtual SbBool affectsState() const
static SoNode * getByName(const SbName &amp;name)
static int getByName(const SbName &amp;name, SoNodeList &amp;list)
static SoType getClassTypeId()</code></pre><p>Methods from class SoFieldContainer:</p><pre><code>void setToDefaults()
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
<p>This is the abstract base class from which all scene graph node classes are derived.</p> <h2>METHODS</h2><p><b>void	</b><b></b><b>setOverride</b><b>(SbBool state)</b> <br/> <br/> Turns override flag on or off.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isOverride</b><b>() const</b> <br/> <br/> Returns the state of the override flag.</p>
<p> <br/> <br/> <b>SoNode *	</b><b></b><b>copy</b><b>(SbBool copyConnections = FALSE) const</b> <br/> <br/> Creates and returns an exact copy of the node. If the node is a group, it copies the children as well. If <b>copyConnections</b> is TRUE (it is FALSE by default), any connections to (but not from) fields of the node are copied, as well. Note that multiple references to a node under the node to be copied will result in multiple references to the copy of that node.</p>
<p> <br/> <br/> <b>virtual SbBool	</b><b></b><b>affectsState</b><b>() const</b> <br/> <br/> Returns TRUE if a node has an effect on the state during traversal. The default method returns TRUE. Node classes (such as <b>SoSeparator</b>) that isolate their effects from the rest of the graph override this method to return FALSE.</p>
<p> <br/> <br/> <b>static SoNode *	</b><b></b><b>getByName</b><b>(const SbName &amp;name)</b> <br/> <br/> <b>static int	</b><b></b><b>getByName</b><b>(const SbName &amp;name, SoNodeList &amp;list)</b> <br/> <br/> A node's name can be set using <b>SoBase::setName()</b>. These methods allow nodes to be looked up by name. The first one returns the last node given the specified name. The second one returns the number of nodes with the given name, and adds to <b>list</b> pointers to those nodes.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for the <b>SoNode</b> class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoSearchAction</b> <br/> <br/> If the node pointer, type, or name matches the search criteria, returns a path to the node.</p>
<p> <br/> <b>SoWriteAction</b> <br/> <br/> Writes the contents of the node to the current <b>SoOutput</b>.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<p>This is an abstract class. See the reference page of a derived class for the format and default values.</p> <h2>SEE ALSO</h2>
<p><b>SoPath, SoAction, SoNodeKit</b></p>
