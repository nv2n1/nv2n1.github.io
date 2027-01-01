---
title: "SoBaseKit(3)"
name: "sobasekit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sobasekit/"
description: "SoBaseKit – base class for all node kits"
---

<p>SoBaseKit – base class for all node kits</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodekits/SoBaseKit.h&gt;</code></pre><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoBaseKit:</p><pre><code>SoBaseKit()
static const SoNodekitCatalog * getClassNodekitCatalog() const
virtual const SoNodekitCatalog * getNodekitCatalog() const
virtual SoNode * getPart(const SbName &amp;partName, SbBool makeIfNeeded)
SbString getPartString(const SoBase *part)
virtual SoNodeKitPath * createPathToPart(const SbName &amp;partName, SbBool makeIfNeeded, const SoPath *pathToExtend = NULL)
virtual SbBool setPart(const SbName &amp;partName, SoNode *newPart)
SbBool set(char *partName, char *parameters)
SbBool set(char *nameValuePairs)
static SbBool isSearchingChildren()
static void setSearchingChildren(SbBool newVal)
static SoType getClassTypeId()</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
SbBool isOverride() const
SoNode * copy(SbBool copyConnections = FALSE) const
virtual SbBool affectsState() const
static SoNode * getByName(const SbName &amp;name)
static int getByName(const SbName &amp;name, SoNodeList &amp;list)</code></pre><p>Methods from class SoFieldContainer:</p><pre><code>void setToDefaults()
SbBool hasDefaultValues() const
SbBool fieldsAreEqual(const SoFieldContainer *fc) const
void copyFieldValues(const SoFieldContainer *fc, SbBool copyConnections = FALSE)
void get(SbString &amp;fieldDataString)
virtual int getFields(SoFieldList &amp;resultList) const
virtual SoField * getField(const SbName &amp;fieldName) const
SbBool getFieldName(const SoField *field, SbName &amp;fieldName) const
SbBool isNotifyEnabled() const
SbBool enableNotify(SbBool flag)</code></pre><p>Methods from class SoBase:</p><p>void ref() void unref() const void unrefNoDelete() const void touch() virtual SoType getTypeId() const SbBool isOfType(SoType type) const virtual void setName(const SbName &amp;name) virtual SbName getName() const</p><p>Macros from class SoBaseKit:</p><pre><code>SO_GET_PART(kit, partName, partClass)
SO_CHECK_PART(kit, partName, partClass)</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class from which all nodekit nodes are derived. Nodekits provide a convenient mechanism for creating groups of scene graph nodes with some larger meaning. When you create a shape node such as an indexed face set, for example, you almost always precede it with a coordinate node. You may also want to add a transform node or specify properties with material, drawing style, material binding, etc. Instead of creating each of these nodes individually and then arranging them into a subgraph, you can use a nodekit of the appropriate type (in this case, <b>SoShapeKit</b>).</p>
<p>Each class of nodekit has a <i>nodekit catalog</i> (<b>SoNodekitCatalog</b>) that describes the nodes in the subgraph, referred to as <i>parts</i>. The catalog has an entry for each part, with information such as the <i>partName</i>, <i>partType</i>, and <i>nullByDefault</i> (if FALSE the constructor creates it). The catalog also describes the arrangement of parts in the subgraph. (Other information is described below; a complete description is in the <b>SoNodekitCatalog</b> reference page.)</p>
<p>If we regard the scene graph arrangement as a branching tree, then the top node (root) of the arrangement is always the nodekit itself. The leaf nodes are those at the bottom (containing no children). Some leaves of the tree are defined in the catalog to be <i>public</i> parts, while other leaves are <i>private</i>. All non-leaf parts are considered internal to the nodekit structure and are marked private. Public parts are accessible; they may be requested, changed, or set by the programmer with member functions such as <b>getPart()</b>. Private parts are not accessible, so methods such as <b>getPart()</b> will have no effect on them. For example, if you call <b>getPart()</b> to retrieve a private part, <b>NULL</b> will be returned even when the part exists.</p>
<p>Every nodekit reference page has a Parts section describing the function of each public part it adds to those inherited from its parent class. Also, a Catalog Parts section has tables of often-needed information from the catalog (part type, etc.). These tables include all public parts, both new and inherited. Only the public parts of a nodekit are described in the reference pages. Nodekits take care of the rest for you; they automatically arrange the subgraph, creating and deleting the private parts when necessary. (The <b>SoNodekitCatalog</b> reference page has methods for finding out the part names and arrangement of all parts, both public and private.)</p>
<p>The nodekit catalog is a template shared by all instances of a class. They use the shared catalog as a <i>guide</i> when creating parts (i.e., constructing actual nodes), but each instance stores its own parts separately. Moreover, nodekits are <i>not</i> <b>SoGroup</b> nodes, and parts are added as <i>hidden children</i>; you can only access parts with the methods of <b>SoBaseKit</b> and its derived classes.</p>
<p>Any public part may be retrieved with <b>getPart()</b>, installed with <b>setPart()</b>, or removed by giving a <b>NULL</b> argument to <b>setPart()</b>. Paths from the nodekit down to a part can be created by <b>createPathToPart()</b>.</p>
<p>By default, parts are not created until the user requests or sets them. This keeps the subgraph uncluttered and efficient for traversal. Additionally, removing a part (setting it to NULL) has the extra effect of removing any internal parts that are no longer needed.</p>
<p>Since nodekits hide their children, any <b>SoPath</b> containing nodekits will end at the topmost nodekit. However, since nodekits may be nested within other nodekits, you may wish to cast an <b>(SoPath *)</b> into an <b>(SoNodeKitPath *)</b>. The methods of <b>SoNodeKitPath</b> allow you to view all nodekits that lie on the path (see the reference page for <b>SoNodeKitPath</b>).</p>
<p>Public parts in the nodekit catalog fall into three categories:</p>
<p>[1] <i>regular nodes</i></p>
<p>[2] <i>nodekits</i>, or <i>nested nodekits</i> (which may nest recursively). Any node which is public in a nested nodekit is accessible to the higher level nodekit(s) that contains it. The description of <b>getPart()</b> below shows how to refer to nested parts by name (e.g., <b>&quot;appearance.material&quot;</b>). This works for any nodekit method that takes a part name for an argument.</p>
<p>[3] <i>lists</i>, or <i>list parts</i>. These parts group together children (<i>list elements</i>) of a particular type or types. As with nested nodekits, you can refer to individual elements using notation described in <b>getPart()</b> (e.g., <b>&quot;childList[0]&quot;</b>, or if the list elements are in turn nodekits, <b>&quot;childList[2].transform&quot;</b>).</p>
<p>When the catalog denotes that a part is a list, the part itself is always a node of type <b>SoNodeKitListPart</b>. The catalog specifies a set of permissible <b>listItemTypes</b> and a <b>listContainerType</b> for that part. It gives this information to the <b>SoNodeKitListPart</b> when it creates it. From then on, the list part will enforce type checking. So even if you retrieve the <b>SoNodeKitListPart</b> with <b>getPart()</b>, you will not be able to add illegal children. (See the <b>SoNodeKitListPart</b> reference page for more information). As an example, the <i>callbackList</i> part of <b>SoBaseKit</b> has an <b>SoSeparator</b> container and allows only <b>SoCallback</b> and <b>SoEventCallback</b> nodes in the list. Children may be added, retrieved, and removed from an <b>SoNodeKitListPart</b> node using methods that parallel those of <b>SoGroup</b>. However, type-checking is strictly enforced.</p>
<p>Note that, although all public parts are leaves in the nodekit catalog, you are free to add children to them (assuming that they are groups, nodekits, or list parts). A part's status as a leaf in the catalog just means that the nodekit will not manage the part's children. For example, <b>SoWrapperKit</b> has a part called <i>contents</i> with a part type of <b>SoSeparator</b>. You can put whatever you want underneath the separator, as long as <i>contents</i> itself is an <b>SoSeparator</b>.</p>
<p>Thus, a nodekit only controls a section of the scene graph. Above and below that section, anything goes.</p>
<p>However, when nodekits are nested, they effectively create a larger `known' section of the scene graph. For example, the <i>appearance</i> part of the <b>SoSeparatorKit</b> is a leaf node in the <b>SoSeparatorKit</b> catalog. But <i>appearance</i> is in turn an <b>SoAppearanceKit</b>, containing parts such as <i>material</i> and <i>drawStyle</i>. The two nodekits combine to make an even larger template, which the <b>SoSeparatorKit</b> can examine by looking at the catalogs for both classes. So an <b>SoSeparatorKit</b> can successfully return a part named <b>&quot;material&quot;</b>; first it finds (or creates) the <i>appearance</i> part, then it gets the <i>material</i> by calling <b>getPart()</b> on the <i>appearance</i>.</p>
<p>When the catalog defines the <b>listItemTypes</b> of a list part to be nodekits, the name-able space expands further. For example, <b>SoSeparatorKit</b> has a part <i>childList</i> which permits only <b>SoSeparatorKits</b>, so each list element can be further searched. Hence the name <b>&quot;childList[0].childList[1].childList[2].material&quot;</b> is perfectly legal.</p> <h2>PARTS</h2><p><b>(SoNodeKitListPart)	</b><b></b><b>callbackList</b><b></b> <br/> <br/> This is the only part that the base class <b>SoBaseKit</b> creates. It is a public part that is inherited by <i>all</i> nodekits. It provides an easy way to add callbacks for a nodekit to use during action traversal (e.g. <b>SoHandleEventAction</b>). It is a list part and may contain numerous <b>SoCallback</b> and/or <b>SoEventCallback</b> nodes.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoBaseKit</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns the <b>SoNodekitCatalog</b> for the class <b>SoBaseKit</b>.</p>
<p> <br/> <br/> <b>virtual const SoNodekitCatalog *</b> 	<b>getNodekitCatalog</b><b>() const</b> <br/> <br/> Returns the <b>SoNodekitCatalog</b> for this instance of <b>SoBaseKit</b>. While each instance of a given class creates its own distinct set of parts (which are actual nodes), all instances share the same catalog (which describes the parts but contains no actual node pointers).</p>
<p> <br/> <br/> <b>virtual SoNode *	</b><b></b><b>getPart</b><b>(const SbName &amp;partName, SbBool makeIfNeeded)</b> <br/> <br/> Searches the nodekit catalog (and those of all nested nodekits) for the part named <b>partName</b>. Returns a pointer to the part if a <i>match is found</i>, the part is <i>public</i>, and the part has <i>already been built</i>. If no match is found, or if the part is <i>private</i>, <b>NULL</b> is returned. If <b>partName</b> is in the catalog (or that of one of its nested nodekit parts), but the part has not been built yet, the argument <b>makeIfNeeded</b> determines the course of action. When <b>makeIfNeeded</b> is <b>FALSE</b>, <b>NULL</b> is returned; when <b>makeIfNeeded</b> is <b>TRUE</b>, <b>getPart()</b> will create the part (as well as any necessary intermediary parts), put it in the correct place, and return a pointer to the newly created part.</p>
<p>Elements of <i>list parts</i> and parts within nested nodekits can all be retrieved with <b>getPart()</b> The full syntax for legal <b>partName</b> arguments is given below.</p>
<p><i>Part name BNF notation</i>:</p>
<p><b>partName = singleName | compoundName</b></p>
<p><b>compoundName = singleName | compoundName.singleName</b></p>
<p><b>singleName = singlePartName | singleListElementName</b></p>
<p><b>singlePartName =</b> the name of any single part in the catalog (including those that are lists or nodekits), or in the recursively nested catalogs of any of its parts.</p>
<p><b>singleListElementName = singleListName[index]</b></p>
<p><b>singleListName =</b> the name of any single list-type part in the catalog, or in the recursively nested catalogs of any of its parts.</p>
<p><b>index = integer</b></p>
<p>Examples of valid part names are:</p>
<p>&quot;transform&quot;, &quot;appearance.material&quot;, &quot;childList[2].drawStyle&quot;, &quot;foot&quot;, &quot;bird.leftLeg.foot&quot;, &quot;octopus.leg[4].suctionCup[2].material&quot;</p>
<p> <br/> <br/> <b>SbString	</b><b></b><b>getPartString</b><b>(const SoBase *part)</b> <br/> <br/> Given a node or a path to a node, checks if the part exists in the nodekit, in a nested nodekit, or an element of a list part. If so, returns a string describing the part name; otherwise, returns an empty string (&quot;&quot;).</p>
<p> <br/> <br/> <b>virtual SoNodeKitPath *	</b><b></b><b>createPathToPart</b><b>(const SbName &amp;partName, SbBool makeIfNeeded, const SoPath *pathToExtend = NULL)</b> <br/> <br/> Returns a path that begins at this nodekit and ends at <b>partName</b>. Searching for the part is the same as in <b>getPart()</b>. <b>NULL</b> is returned if <b>partName</b> cannot be found, or if <b>makeIfNeeded</b> is <b>FALSE</b> and the part is not yet built. If the the part is retrieved and the argument <b>pathToExtend</b> is <b>NULL</b>, the path returned begins at <b>this</b> and ends at <b>partName</b>. If <b>pathToExtend</b> is not <b>NULL</b>, the path created is a copy of <b>pathToExtend</b> with entries appended all the way down to <b>partName</b>. It is okay for <b>pathToExtend</b> to go beyond the nodekit; extra nodes will be popped off the tail before continuing from <b>this</b> down to <b>partName</b>.</p>
<p> <br/> <br/> <b>virtual SbBool	</b><b></b><b>setPart</b><b>(const SbName &amp;partName, SoNode *newPart)</b> <br/> <br/> Inserts the given node (not a copy) as the new part specified by <b>partName</b>. See <b>getPart()</b> for the syntax of <b>partName</b>. This method adds any extra nodes needed to fit the part into the nodekit's catalog. For example, if you call:</p>
<pre><b></b>
<b>mySepKit-&gt;setPart(&quot;childList[0]&quot;, myNewChild);</b>
<b></b></pre><p><br/>
the kit may need to create the part <i>childList</i> before it can install <b>myNewChild</b>. Run-time type checking verifies that the node type of <b>newPart</b> matches the type called for by <b>partName</b>. For example, if <b>partName</b> was a <i>material</i> for an <b>SoSeparatorKit</b>, but <b>newPart</b> was an <b>SoTransform</b> node, then the node would not be installed, and <b>FALSE</b> would be returned.</p><p>If <b>newPart</b> is <b>NULL</b>, then the node specified by <b>partName</b> is removed. If this renders any private parts useless (as occurs when you remove the last child of an <b>SoGroup</b> node), they will also be removed. Hence nodekits do not retain unnecessary nodes.</p>
<p><b>TRUE</b> is returned on success, and <b>FALSE</b> upon error.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>set</b><b>(char *partName, char *parameters)</b> <br/> <br/> <b>SbBool	</b><b></b><b>set</b><b>(char *nameValuePairs)</b> <br/> <br/> These functions allow field values of parts (nodes) to be set. If <b>partName</b> and <b>parameters</b> are used, then a single part is specified by <b>partName</b>; the field values are specified in <b>parameters</b>. The format of <b>paramaters</b> is the Inventor File Format syntax. For example,</p>
<pre><b></b>
<b>mySepKit-&gt;set(&quot;material&quot;, &quot;diffuseColor 1 0 0 shininess 0.6&quot;);</b>
<b></b></pre><p><br/>
sets the part <i>material</i> to the values <b>&quot;diffuseColor 1 0 0 shininess 0.6&quot;</b>. The values used in <b>parameters</b> must of course be appropriate for the node-type to which <b>partName</b> belongs. In this case, the nodekit <b>SoSeparatorKit</b> has a part named <i>material</i> which is of type <b>SoMaterial</b>.</p><p>The <b>nameValuePairs</b> syntax can be used to set the field values in several different parts simultaneously. In this case, the argument string, <b>nameValuePairs</b> contains <i>name-value</i> pairs: <b>&quot;partName1 { parameters1 } ... partNameN { parametersN }&quot;</b>.</p>
<p>For example,</p>
<pre><b></b>
<b>mySepKit-&gt;set(&quot;material { diffuseColor 1 1 1 }</b>
<b>            transform { translation 4 3 .6 }&quot;);</b>
<b>mySepKit-&gt;set(&quot;childList[0].material { ambientColor .5 .5 .5 }&quot;);</b></pre>
<p> <br/> <br/> <b>static SbBool	</b><b></b><b>isSearchingChildren</b><b>()</b> <br/> <br/> <b>static void	</b><b></b><b>setSearchingChildren</b><b>(SbBool newVal)</b> <br/> <br/> Sets and queries if nodekit children are searched during <b>SoSearchAction</b> traversal. By default, they are not.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>MACROS</h2>
<p><b>SO_GET_PART</b><b>(kit, partName, partClass)</b> <b>	</b> <br/> <br/> Calls <b>getPart()</b> with <b>makeIfNeeded</b> set to <b>TRUE</b>, then casts the result to the type <b>partClass</b>. Note that in the debug library, this macro checks to see if the part is of type <b>partClass</b>, while the regular library does no type checking.</p>
<p> <br/> <b>SO_CHECK_PART</b><b>(kit, partName, partClass)</b> <b>	</b> <br/> <br/> Calls <b>getPart()</b>, but with <b>makeIfNeeded</b> set to <b>FALSE</b>, then casts the result to the type <b>partClass</b>. Note that in the debug library, this macro checks to see if the part is of type <b>partClass</b>, while the regular library does no type checking.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoHandleEventAction</b> <br/> <br/> Behaves like an <b>SoGroup</b>. Traverses each child in order.</p>
<p> <br/> <b>SoRayPickAction</b> <br/> <br/> Traverses each child in order. Then, for any pick containing the kit on its path, makes an <b>SoNodeKitDetail</b> as follows: Sets the <b>&quot;detailNodeKit&quot;</b> (retrievable with <b>SoNodeKitDetail::getNodeKit()</b>) to be a pointer to itself. Sets the <b>&quot;detailPart&quot;</b> (retrievable with <b>SoNodeKitDetail::getPart()</b>) to be a pointer to the kit's leaf-most part that lies on the pickPath. Sets the <b>&quot;detailPartName&quot;</b> (retrievable with <b>SoNodeKitDetail::getPartName()</b>) to be the partName of that part, as found in the catalog.</p>
<p>Does not descend into nested nodekits. Each nodekit along the path is the <b>&quot;detailPart&quot;</b> in its parent's detail. However, if the pick path goes through a list part, a pointer to the child is used for the <b>&quot;detailPart&quot;</b>, and <b>&quot;detailPartName&quot;</b> is of the form <b>&quot;listName[i]&quot;</b>.</p>
<p> <br/> <b>SoGetMatrixAction</b> <br/> <br/> Behaves like an <b>SoGroup</b>. Does nothing unless the kit is in the middle of the path chain the action is being applied to. If so, the children up to and including the next node in the chain are traversed.</p>
<p> <br/> <b>SoSearchAction</b> <br/> <br/> First, searches itself like an <b>SoNode</b>. Then, checks the value of <b>isSearchingChildren()</b>. If TRUE, traverses the children in order. If FALSE, returns.</p>
<p> <br/> <b>SoWriteAction</b> <br/> <br/> Begins by writing out regular fields, then writes out the parts. A nodekit does <i>not</i> write out its parts the way an <b>SoGroup</b> writes out its children. Instead, it writes each part as an <b>SoSFNode</b> field. First the partName is written, then the node being used for that part.</p>
<p>To keep the files terse, nodekits write out as few parts as possible. However, nodekits <i>always</i> write a part if another instance or a path is writing it. If this is not the case, parts are left out according to the following rules:</p>
<p>[1] NULL parts only write if the catalog states they are created by default.</p>
<p>[2] Empty <b>SoGroup</b> and <b>SoSeparator</b> nodes do not write.</p>
<p>[3] Non-leaf parts only write if they have non-default field values.</p>
<p>[4] List parts only write if they have children or if the container node has non-default field values.</p>
<p>[5] Nested nodekit parts only write if they need to write one or more parts, or if they have non-default field values.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>BaseKit {</b>
callbackList	NULL
}</pre> <h2>SEE ALSO</h2>
<p><b>SoAppearanceKit, SoCameraKit, SoLightKit, SoNodeKit, SoNodeKitDetail, SoNodeKitListPart, SoNodeKitPath, SoNodekitCatalog, SoSceneKit, SoSeparatorKit, SoShapeKit, SoWrapperKit</b></p>
