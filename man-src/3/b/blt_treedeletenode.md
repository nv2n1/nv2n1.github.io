---
title: "Blt_TreeDeleteNode(3)"
name: "blt_treedeletenode"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt_treedeletenode/"
description: "Blt_TreeDeleteNode – Deletes a node and its descendants."
---

<p>Blt_TreeDeleteNode – Deletes a node and its descendants.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bltTree.h&gt;
Blt_TreeNode
Blt_TreeDeleteNode(tree, node)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Blt_Tree	<i>tree</i>	(in)</dt> 
<dd>Tree containing the node.</dd> 
<dt>Blt_TreeNode	<i>node</i>	(in)</dt> 
<dd>Node to be deleted.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This procedure deletes a given node and all it descendants from a tree data object.</p>
<p>The arguments are as follows:</p>
<dl> 
<dt><i>tree</i></dt> 
<dd>The tree containing the parent node.</dd> 
<dt><i>node</i></dt> 
<dd>Node to be deleted. The node and its descendant nodes are deleted. Each node's data values are deleted also. The reference count of the Tcl_Obj is decremented.</dd>
</dl>
<p>Since all tree objects must contain at least a root node, the root node itself can't be deleted unless the tree is released and destroyed. Therefore you can clear a tree by deleting its root, but the root node will remain until the tree is destroyed.</p> <h2>RETURNS</h2>
<p>Always returns TCL_OK. Errors generated in a notification callbacks are backgrounded (see <b>Tcl_TreeCreateNotifyHandler</b>).</p> <h2>EXAMPLE</h2>
<p>The following example deletes the root node.</p> <pre>
Blt_TreeNode root;
root = Blt_TreeRootNode(token);
Blt_TreeDeleteNode(token, root);</pre>  <h2>NOTIFICATIONS</h2>
<p><b>Blt_TreeDeleteNode</b> can trigger tree notify events. You can be notified whenever a node is deleted by using the <b>Blt_TreeCreateNotifyHandler</b>. A callback routine is registered that will be automatically invoked whenever a node is deleted via <b>Blt_TreeDeleteNode</b> to the tree.</p> <h2>KEYWORDS</h2>
<p>tree, token</p>
