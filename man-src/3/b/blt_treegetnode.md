---
title: "Blt_TreeGetNode(3)"
name: "blt_treegetnode"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt_treegetnode/"
description: "Blt_TreeGetNode – Finds the node from the ID."
---

<p>Blt_TreeGetNode – Finds the node from the ID.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bltTree.h&gt;
Blt_TreeNode
Blt_TreeGetNode(tree, number)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Blt_Tree	<i>tree</i>	(in)</dt> 
<dd>Tree containing the requested node.</dd> 
<dt>unsigned int	<i>number</i>	(in)</dt> 
<dd>Serial number of the requested node.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This procedure returns a node in a tree object based upon a give serial number. The node is searched using the serial number.</p>
<p>The arguments are as follows:</p>
<dl> 
<dt><i>tree</i></dt> 
<dd>The tree containing the requested node.</dd> 
<dt><i>number</i></dt> 
<dd>The serial number of the requested node.</dd>
</dl> <h2>RETURNS</h2>
<p>The node represented by the given serial number is returned. If no node with that ID exists in <i>tree</i> then NULL is returned.</p> <h2>EXAMPLE</h2>
<p>The following example gets the node from a serial number.</p> <pre>
unsigned int number;
Blt_TreeNode node;
Blt_TreeToken token;
...
node = Blt_TreeGetNode(token, number);
if (node == NULL) {
    printf(&quot;no node with ID %d exists\n&quot;, number);
} else {
    printf(&quot;node found: label is %s\n&quot;, Blt_TreeNodeLabel(node));
}</pre>  <h2>KEYWORDS</h2>
<p>Tcl_TreeCreateNode, Tcl_TreeDeleteNode</p>
