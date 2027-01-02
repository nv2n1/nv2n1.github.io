---
title: "Blt_Tree(3)"
name: "blt_tree"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt_tree/"
description: "Blt_Tree – Tree data object."
---

<p>Blt_Tree – Tree data object.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bltTree.h&gt;
struct Blt_Tree {
Tcl_Alloc(size)
Tcl_Free(ptr)
char *
Tcl_Realloc(ptr, size)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int	<i>size</i>	(in)</dt> 
<dd>Size in bytes of the memory block to allocate.</dd> 
<dt>char	<i>*ptr</i>	(in)</dt> 
<dd>Pointer to memory block to free or realloc.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures provide a platform and compiler independent interface for memory allocation. Programs that need to transfer ownership of memory blocks between Tcl and other modules should use these routines rather than the native <b>malloc()</b> and <b>free()</b> routines provided by the C run-time library.</p>
<p><b>Tcl_Alloc</b> returns a pointer to a block of at least <i>size</i> bytes suitably aligned for any use.</p>
<p><b>Tcl_Free</b> makes the space referred to by <i>ptr</i> available for further allocation.</p>
<p><b>Tcl_Realloc</b> changes the size of the block pointed to by <i>ptr</i> to <i>size</i> bytes and returns a pointer to the new block. The contents will be unchanged up to the lesser of the new and old sizes. The returned location may be different from <i>ptr</i>.</p> <h2>TREE OBJECT ROUTINES</h2>
<p>The following library routines allow you to create and destroy tree objects. Each tree object has a name that uniquely identifies it. Tree objects can also be shared. For example, the <b>tree</b> and <b>hiertable</b> commands may access the same tree data object. Each client grabs a token associated with the tree. When all tokens are released the tree data object is automatically destroyed.</p>
<dl> 
<dt><b>Blt_TreeCreate</b></dt> 
<dd>Create a tree data object and optionally obtains a token associated with it.</dd> 
<dt><b>Blt_TreeExists</b></dt> 
<dd>Indicates if a tree by a given name exists.</dd> 
<dt><b>Blt_TreeGetToken</b></dt> 
<dd>Obtains a token for an existing tree data object.</dd> 
<dt><b>Blt_TreeReleaseToken</b></dt> 
<dd>Releases a token for a tree data object. The tree object is deleted when all outstanding tokens have been released.</dd> 
<dt><b>Blt_TreeName</b></dt> 
<dd>Returns the name of the tree object.</dd> 
<dt><b>Blt_TreeChangeRoot</b></dt> 
<dd>Specifies a node as the new root to a tree.</dd>
</dl> <h2>TREENODE ROUTINES</h2>
<p>Tree objects initially contain only a root node. You can add or delete nodes with the following routines.</p>
<dl> 
<dt><b>Blt_TreeCreateNode</b></dt> 
<dd>Creates a new child node for a given parent in the tree.</dd> 
<dt><b>Blt_TreeDeleteNode</b></dt> 
<dd>Deletes a node and its children.</dd> 
<dt><b>Blt_TreeNodeId</b></dt> 
<dd>Returns the unique node identifier for a node.</dd> 
<dt><b>Blt_TreeGetNode</b></dt> 
<dd>Gets a node based upon its identifier.</dd> 
<dt><b>Blt_TreeFindChild</b></dt> 
<dd>Searches for a child node given by its label in a parent node.</dd> 
<dt><b>Blt_TreeNodeLabel</b></dt> 
<dd>Returns the current label for a node.</dd> 
<dt><b>Blt_TreeRelabelNode</b></dt> 
<dd>Resets a node's label.</dd> 
<dt><b>Blt_TreeNodePath</b></dt> 
<dd>Returns the fullpath to a node.</dd> 
<dt><b>Blt_TreeNodeDepth</b></dt> 
<dd>Returns the depth of the node.</dd> 
<dt><b>Blt_TreeNodeDegree</b></dt> 
<dd>Returns the number of children for a node.</dd> 
<dt><b>Blt_TreeIsLeaf</b></dt> 
<dd>Indicates if a node has no children.</dd> 
<dt><b>Blt_TreeIsBefore</b></dt> 
<dd>Indicates if a node is before another node in depth-first search order.</dd> 
<dt><b>Blt_TreeIsAncestor</b></dt> 
<dd>Indicates if a node is an ancestor or another.</dd> 
<dt><b>Blt_TreeSortNode</b></dt> 
<dd>Sorts the children of a node.</dd> 
<dt><b>Blt_TreeSize</b></dt> 
<dd>Returns the number of nodes in a node and its descendants.</dd> 
<dt><b>Blt_TreeMoveNode</b></dt> 

</dl> <h2>NODE NAVIGATION</h2>
<p>Each node can have zero or more children nodes. These routines let you navigate the tree hierarchy.</p>
<dl> 
<dt><b>Blt_TreeNodeParent</b></dt> 
<dd>Returns the parent node.</dd> 
<dt><b>Blt_TreeFirstChild</b></dt> 
<dd>Returns the first child of a parent node.</dd> 
<dt><b>Blt_TreeLastChild</b></dt> 
<dd>Returns the last child of a parent node.</dd> 
<dt><b>Blt_TreeNextSibling</b></dt> 
<dd>Returns the next sibling node in the parent's list of children.</dd> 
<dt><b>Blt_TreePrevSibling</b></dt> 
<dd>Returns the previous sibling node in the parent's list of children.</dd> 
<dt><b>Blt_TreeRootNode</b></dt> 
<dd>Returns the root node of the tree.</dd> 
<dt><b>Blt_TreeNextNode</b></dt> 
<dd>Returns the next node in depth-first order.</dd> 
<dt><b>Blt_TreePrevNode</b></dt> 
<dd>Returns the previous node in depth-first order.</dd> 
<dt><b>Blt_TreeEndNode</b></dt> 
<dd>Returns the last node in the tree as determined by depth-first order.</dd> 
<dt><b>Blt_TreeApply</b></dt> 
<dd>Walks through a node and all it descendants, applying a given callback procedure.</dd> 
<dt><b>Blt_TreeApplyDFS</b></dt> 
<dd>Walks through a node and all it descendants in depth-first search order, applying a given callback procedure.</dd> 
<dt><b>Blt_TreeApplyBFS</b></dt> 
<dd>Walks through a node and all it descendants in breadth-first search order, applying a given callback procedure.</dd>
</dl> <h2>NODE DATA VALUES</h2>
<p>Data values can be stored at any node. Values have by both a string key and a Tcl_Obj value. Data value keys do not have to be homogenous across all nodes (i.e. nodes do not have to contain the same keys). There is also a special node array data type.</p>
<dl> 
<dt><b>Blt_TreeGetValue</b></dt> 
<dd>Gets the node data value given by a key.</dd> 
<dt><b>Blt_TreeValueExists</b></dt> 
<dd>Indicates if a node data value given by a key exists.</dd> 
<dt><b>Blt_TreeSetValue</b></dt> 
<dd>Sets a node's value of a key.</dd> 
<dt><b>Blt_TreeUnsetValue</b></dt> 
<dd>Remove the node data value and key.</dd> 
<dt><b>Blt_TreeGetArrayValue</b></dt> 
<dd>Gets the node data array value given by a key and an array index.</dd> 
<dt><b>Blt_TreeSetArrayValue</b></dt> 
<dd>Sets the node data array value given by a key and an array index.</dd> 
<dt><b>Blt_TreeUnsetArrayValue</b></dt> 
<dd>Remove the node data array value.</dd> 
<dt><b>Blt_TreeArrayValueExists</b></dt> 
<dd>Determines if an array element by a given index exists.</dd> 
<dt><b>Blt_TreeFirstKey</b></dt> 
<dd>Returns the key of the first value in the node.</dd> 
<dt><b>Blt_TreeNextKey</b></dt> 
<dd>Returns the key of the next value in the node.</dd> 
<dt><b>Blt_TreePrivateValue</b></dt> 
<dd>Lock the value to current client, making it private.</dd> 
<dt><b>Blt_TreePublicValue</b></dt> 
<dd>Unlock the value so that all clients can access it.</dd> 
<dt><b>Blt_TreeGetKey</b></dt> 

</dl> <h2>NODE TRACES</h2>
<dl> 
<dt><b>Blt_TreeCreateTrace</b></dt> 
<dd>Sets up a trace callback to be invoked when the node value is read, set, or unset.</dd> 
<dt><b>Blt_TreeDeleteTrace</b></dt> 
<dd>Deletes an existing trace.</dd>
</dl> <h2>NODE EVENTS</h2>
<dl> 
<dt><b>Blt_TreeCreateEventHandler</b></dt> 
<dd>Sets up a callback to be invoked when events (create, delete, relabel, etc) take place on a node.</dd> 
<dt><b>Blt_TreeDeleteEventHandler</b></dt> 
<dd>Deletes an existing node callback.</dd>
</dl> <h2>KEYWORDS</h2>
<p>alloc, allocation, free, malloc, memory, realloc</p>
