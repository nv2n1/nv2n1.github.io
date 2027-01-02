---
title: "Blt_TreeCreateNode(3)"
name: "blt_treecreatenode"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt_treecreatenode/"
description: "Blt_TreeCreateNode – Creates a node in a tree data object."
---

<p>Blt_TreeCreateNode – Creates a node in a tree data object.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bltTree.h&gt;
Blt_TreeNode
Blt_TreeCreateNode(tree, parent, name, position)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Blt_Tree	<i>tree</i>	(in)</dt> 
<dd>Tree containing the parent node.</dd> 
<dt>Blt_TreeNode	<i>parent</i>	(in)</dt> 
<dd>Node in which to insert the new child.</dd> 
<dt>const char	<i>*name</i>	(in)</dt> 
<dd>Node label. If NULL, a label will automatically be generated.</dd> 
<dt>int	<i>position</i>	(in)</dt> 
<dd>Position in the parent's list of children to insert the new node.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This procedure creates a new node is a tree data object. The node is initially empty, but data values can be added with <b>Blt_TreeSetValue</b>. Each node has a serial number that identifies it within the tree. No two nodes in the same tree will ever have the same ID. You can find a node's ID with <b>Blt_TreeNodeId</b>.</p>
<p>The arguments are as follows:</p>
<dl> 
<dt><i>tree</i></dt> 
<dd>The tree containing the parent node.</dd> 
<dt><i>parent</i></dt> 
<dd>Node in which the new child will be inserted.</dd> 
<dt><i>name</i></dt> 
<dd>Label of the new node. If <i>name</i> is NULL, a label in the form &quot;<b>node0</b>&quot;, &quot;<b>node1</b>&quot;, etc. will automatically be generated. <i>Name</i> can be any string. Labels are non-unique. A parent can contain two nodes with the same label. Nodes can be relabeled using <b>Blt_TreeRelabelNode</b>.</dd> 
<dt><i>position</i></dt> 
<dd>Position the parent's list of children to insert the new node. For example, if <i>position</i> is 0, then the new node is prepended to the beginning of the list. If <i>position</i> is -1, then the node is appended onto the end of the parent's list.</dd>
</dl> <h2>RETURNS</h2>
<p>The new node returned is of type <b>Blt_TreeNode</b>. It's a token that can be used with other routines to add/delete data values or children nodes.</p> <h2>EXAMPLE</h2>
<p>The following example creates a new node from the root node.</p> <pre>
Blt_Tree token;
Blt_TreeNode root, node;
if (Blt_TreeGetToken(interp, &quot;myTree&quot;, &amp;token) != TCL_OK) {
    return TCL_ERROR;
}
root = Blt_TreeRootNode(token);
node = Blt_TreeCreateNode(token, root, &quot;myNode&quot;, -1);</pre>  <h2>NOTIFICATIONS</h2>
<p><b>Blt_TreeCreateNode</b> can trigger tree notify events. You can be notified whenever a node is created by using the <b>Blt_TreeCreateNotifyHandler</b>. A callback routine is registered that will be automatically invoked whenever a new node is added via <b>Blt_TreeCreateNode</b> to the tree.</p> <h2>KEYWORDS</h2>
<p>tree, token</p>
