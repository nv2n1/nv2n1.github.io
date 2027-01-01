---
title: "SoNodeKitListPart(3)"
name: "sonodekitlistpart"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sonodekitlistpart/"
description: "SoNodeKitListPart – group node with restricted children"
---

<p>SoNodeKitListPart – group node with restricted children</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoNodeKitListPart</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodekits/SoNodeKitListPart.h&gt;</code></pre><p>Methods from class SoNodeKitListPart:</p><pre><code>SoNodeKitListPart()
SoType getContainerType() const
void setContainerType(SoType newContainerType )
const SoTypeList &amp; getChildTypes() const
void addChildType(SoType typeToAdd )
SbBool isTypePermitted(SoType typeToCheck ) const
SbBool isChildPermitted(const SoNode *child ) const
void containerSet(const char *fieldDataString )
void lockTypes()
SbBool isTypeLocked() const
void addChild(SoNode *child )
void insertChild(SoNode *child, int childIndex )
SoNode * getChild(int index ) const
int findChild(SoNode *child) const
int getNumChildren() const
void removeChild(int index)
void removeChild(SoNode *child)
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
<p>This node class is very similar to <b>SoGroup</b> with the exception that it specifies restrictions on the type of children that it allows. It is used by nodekits to restrict child types within <i>list parts</i> (see the reference page for <b>SoBaseKit</b>).</p>
<p>By default, any kind of child may be added. Methods of this class allow you to restrict the type of allowable children, and to lock down the types so that this type list may no longer be altered.</p>
<p>Inside the <b>SoNodeKitListPart</b> is a <i>container</i> node, which in turn contains the <i>children</i>. The <i>container</i> node is a hidden child, and the type of node used may be set with <b>setContainerType()</b>. In this way, you can make the nodekitlist behave like a group, a separator, or any other subclass of group. The <i>container</i> is not accessible so that the nodekitlist may retain control over what kinds of children are added.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoNodeKitListPart</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>SoType	</b><b></b><b>getContainerType</b><b>() const</b> <br/> <br/> <b>void	</b><b></b><b>setContainerType</b><b>(SoType newContainerType )</b> <br/> <br/> Gets and sets the type of node used as the <i>container</i>.</p>
<p> <br/> <br/> <b>const SoTypeList &amp;	</b><b></b><b>getChildTypes</b><b>() const</b> <br/> <br/> Returns the permitted child node types. By default, any type of node is permitted, so the list contains one entry of type <b>SoNode</b>.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>addChildType</b><b>(SoType typeToAdd )</b> <br/> <br/> Permits the node type <b>typeToAdd</b> as a child. The first time the <b>addChildType()</b> method is called, the default of <b>SoNode</b> is overridden and only the new <b>typeToAdd</b> is permitted. In subsequent calls to <b>addChildType()</b>, the <b>typeToAdd</b> is added to the existing types.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isTypePermitted</b><b>(SoType typeToCheck ) const</b> <br/> <br/> Returns whether a node of type <b>typeToCheck</b> may be added as a child.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isChildPermitted</b><b>(const SoNode *child ) const</b> <br/> <br/> Returns whether the node <b>child</b> may be added to this list. This will return TRUE if the type of <b>child</b> is one of the permissible child types.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>containerSet</b><b>(const char *fieldDataString )</b> <br/> <br/> Sends a string to the <b>set()</b> method on the container node. This is how you can set the value of a switch node if the container node is an <b>SoSwitch</b>, for example.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>lockTypes</b><b>()</b> <br/> <br/> This function permanently locks the permitted child types and the container type permanently. Calls to <b>setContainerType()</b> and <b>addChildType()</b> will have no effect after this function is called.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isTypeLocked</b><b>() const</b> <br/> <br/> Returns whether the permitted child types and the container type are locked (i.e. cannot be changed). See <b>lockTypes()</b></p>
<p> <br/> <br/> <b>void	</b><b></b><b>addChild</b><b>(SoNode *child )</b> <br/> <br/> <b>void	</b><b></b><b>insertChild</b><b>(SoNode *child, int childIndex )</b> <br/> <br/> <b>SoNode *	</b><b></b><b>getChild</b><b>(int index ) const</b> <br/> <br/> <b>int	</b><b></b><b>findChild</b><b>(SoNode *child) const</b> <br/> <br/> <b>int	</b><b></b><b>getNumChildren</b><b>() const</b> <br/> <br/> <b>void	</b><b></b><b>removeChild</b><b>(int index)</b> <br/> <br/> <b>void	</b><b></b><b>removeChild</b><b>(SoNode *child)</b> <br/> <br/> <b>void	</b><b></b><b>replaceChild</b><b>(int index, SoNode *newChild)</b> <br/> <br/> <b>void	</b><b></b><b>replaceChild</b><b>(SoNode *oldChild, SoNode *newChild)</b> <br/> <br/> These are the functions used to edit the children. They parallel those of <b>SoGroup</b>, except that they always check the child types against those which are permissible. See <b>SoGroup</b> for details.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>NodeKitListPart {</b>
containerTypeName	&quot;Group&quot;
childTypeNames	&quot;&quot;
containerNode	NULL
}</pre> <h2>SEE ALSO</h2>
<p><b>SoBaseKit, SoNodeKit, SoNodeKitDetail, SoNodeKitPath, SoNodekitCatalog, SoSceneKit, SoSeparatorKit, SoShapeKit, SoWrapperKit</b></p>
