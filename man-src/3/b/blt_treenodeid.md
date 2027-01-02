---
title: "Blt_TreeNodeId(3)"
name: "blt_treenodeid"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt_treenodeid/"
description: "Blt_TreeNodeId – Returns the node serial number."
---

<p>Blt_TreeNodeId – Returns the node serial number.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bltTree.h&gt;
unsigned int
Blt_TreeNodeId(node)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Blt_TreeNode	<i>node</i>	(in)</dt> 
<dd>Node whose ID is to be returned.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This procedure returns the node serial number. The node serial number is useful for programs that export the tree data object to the Tcl programming level. Since node labels (and therefore pathnames) are not unique, the ID can be used to uniquely identify a node.</p>
<p>The arguments are as follows:</p>
<dl> 
<dt><i>node</i></dt> 
<dd>The node whose serial number is returned. The serial number of the root node for example is always 0.</dd>
</dl> <h2>RETURNS</h2>
<p>The serial number of the node. Nodes are given a unique serial number when they are created. You can use the ID to later retrieve the node using <b>Blt_TreeGetNode</b>.</p> <h2>EXAMPLE</h2>
<p>The following example prints the ID of a node.</p> <pre>
printf(&quot;root ID is %s\n&quot;, Blt_TreeNodeId(node));</pre>  <h2>KEYWORDS</h2>
<p>Tcl_TreeCreateNode, Tcl_TreeDeleteNode</p>
