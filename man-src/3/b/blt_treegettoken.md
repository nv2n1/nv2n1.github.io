---
title: "Blt_TreeGetToken(3)"
name: "blt_treegettoken"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt_treegettoken/"
description: "Blt_TreeGetToken – Grabs a token associated with existing tree data object."
---

<p>Blt_TreeGetToken – Grabs a token associated with existing tree data object.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bltTree.h&gt;
int 
Blt_TreeGetToken(interp, name, tokenPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp	<i>*interp</i>	(in)</dt> 
<dd>Interpreter to report results back to.</dd> 
<dt>const char	<i>*name</i>	(in)</dt> 
<dd>Name of an existing tree data object. Can be qualified by a namespace.</dd> 
<dt>Blt_Tree	<i>*tokenPtr</i>	(out)</dt> 
<dd>Points to location to store the client tree token.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This procedure obtains a token to a C-based tree data object. The arguments are as follows:</p>
<dl> 
<dt><i>interp</i></dt> 
<dd>Interpreter to report results back to. If an error occurs, then interp-&gt;result will contain an error message.</dd> 
<dt><i>name</i></dt> 
<dd>Name of an existing tree data object. It's an error if a tree <i>name</i> doesn't already exist. <i>Name</i> can be qualified by a namespace such as <b>fred::myTree</b>. If no namespace qualifier is used, the tree the current namespace is searched, then the global namespace.</dd> 
<dt><i>tokenPtr</i></dt> 
<dd>Points to the location where the returned token is stored. A tree token is used to work with the tree object.</dd>
</dl>
<p>A token for the tree data object is returned. Tree data objects can be shared. For example, the <b>tree</b> and <b>hiertable</b> commands may be accessing the same tree data object. Each client grabs a token that is associated with the tree. When all tokens are released (see <b>Blt_TreeReleaseToken</b>) the tree data object is automatically destroyed.</p> <h2>RETURNS</h2>
<p>A standard Tcl result is returned. If TCL_ERROR is returned, then <i>interp-&gt;result</i> will contain an error message. The following errors may occur:</p>
<ul> <li>No tree exists as <i>name</i>. You can use <b>Tcl_TreeExists</b> to determine if a tree exists beforehand.</li> <li>Memory can't be allocated for the token.</li>
</ul> <h2>EXAMPLE</h2>
<p>The following example allocated a token for an existing tree.</p> <pre>
Blt_Tree token;
if (Blt_TreeGetToken(interp, &quot;myTree&quot;, &amp;token) != TCL_OK) {
    return TCL_ERROR;
}
printf(&quot;tree is %s\n&quot;, Blt_TreeName(token));</pre>  <h2>SEE ALSO</h2>
<p>Tcl_TreeCreate, Tcl_TreeExists, Tcl_TreeReleaseToken</p>
