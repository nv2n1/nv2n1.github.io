---
title: "Blt_TreeReleaseToken(3)"
name: "blt_treereleasetoken"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt_treereleasetoken/"
description: "Blt_TreeReleaseToken – Releases token associated with tree object."
---

<p>Blt_TreeReleaseToken – Releases token associated with tree object.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bltTree.h&gt;
int 
Blt_TreeReleaseToken(token)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Blt_Tree	<i>*token</i>	(in)</dt> 
<dd>Token of tree to be released.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This procedure releases the token associated with a C-based tree data object. When all outstanding tokens for a tree data object have been released, then the data object itself will be freed. The arguments are as follows:</p>
<dl> 
<dt>token</dt> 
<dd>Token of the tree data object to be released. This token was initialized either by <b>Tcl_TreeGetToken</b><i> or </i><i>Blt_TreeCreate</i> earlier.</dd>
</dl> <h2>RETURNS</h2>
<p>Nothing.</p> <h2>EXAMPLE</h2>
<p>The following example creates and then releases a new token.</p> <pre>
Blt_Tree token;
if (Blt_TreeCreate(interp, &quot;myTree&quot;, &amp;token) != TCL_OK) {
    return TCL_ERROR;
}
printf(&quot;tree is %s\n&quot;, Blt_TreeName(token));
/* Tree will be destroyed when the token is released. */
Blt_TreeReleaseToken(token);</pre>  <h2>KEYWORDS</h2>
<p>tree, token</p>
