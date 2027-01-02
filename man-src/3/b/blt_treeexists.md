---
title: "Blt_TreeExists(3)"
name: "blt_treeexists"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt_treeexists/"
description: "Blt_TreeExists – Indicates if a tree exists."
---

<p>Blt_TreeExists – Indicates if a tree exists.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bltTree.h&gt;
int 
Blt_TreeExists(interp, name)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp	<i>*interp</i>	(in)</dt> 
<dd>Interpreter to determine current namespace context.</dd> 
<dt>const char	<i>*name</i>	(in)</dt> 
<dd>Name of an existing tree data object. Can be qualified by a namespace.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This procedure determines if a C-based tree data object exists by a given name. The arguments are as follows:</p>
<dl> 
<dt>interp</dt> 
<dd>Used the determine the current namespace context.</dd> 
<dt>name</dt> 
<dd>Name of an existing tree data object. <i>Name</i> can be qualified by a namespace such as <b>fred::myTree</b>. If no namespace qualifier is used, the current namespace is searched, then the global namespace.</dd>
</dl> <h2>RETURNS</h2>
<p>A boolean result is returned. If the tree exists 1 is returned, 0 otherwise.</p> <h2>EXAMPLE</h2>
<p>The following example checks if a tree &quot;myTree&quot; exists.</p> <pre>
if (!Blt_TreeExists(interp, &quot;myTree&quot;)) {
    fprintf(stderr, &quot;can't find tree \&quot;myTree\\n&quot;);
}
</pre>  <h2>KEYWORDS</h2>
<p>tree, token Tcl_TreeCreate, Tcl_TreeGetToken, Tcl_TreeReleaseToken</p>
