---
title: "Blt_TreeName(3)"
name: "blt_treename"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt_treename/"
description: "Blt_TreeName – Returns the name of the tree data object."
---

<p>Blt_TreeName – Returns the name of the tree data object.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bltTree.h&gt;
char *
Blt_TreeName(tree)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Blt_Tree	<i>tree</i>	(in)</dt> 
<dd>Token for the tree object.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This procedure returns the name of the C-based tree data object. The arguments are as follows:</p>
<dl> 
<dt><i>tree</i></dt> 
<dd>Token for the tree object. The token must have been previously obtained via <b>Blt_TreeGetToken</b> or <b>Blt_TreeCreate</b>.</dd>
</dl> <h2>RETURNS</h2>
<p>The name of the tree object is returned. The name will be fully qualified with a namespace context.</p> <h2>EXAMPLE</h2>
<p>The following example prints the name of the new tree.</p> <pre>
Blt_Tree token;
if (Blt_TreeCreate(interp, NULL, &amp;token) != TCL_OK) {
    return TCL_ERROR;
}
printf(&quot;tree is %s\n&quot;, Blt_TreeName(token));</pre>  <h2>KEYWORDS</h2>
<p>Tcl_TreeGetToken, Tcl_TreeExists, Tcl_TreeReleaseToken</p>
