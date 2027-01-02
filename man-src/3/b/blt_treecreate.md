---
title: "Blt_TreeCreate(3)"
name: "blt_treecreate"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt_treecreate/"
description: "Blt_TreeCreate – Create tree data object."
---

<p>Blt_TreeCreate – Create tree data object.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bltTree.h&gt;
int 
Blt_TreeCreate(interp, name, tokenPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp	<i>*interp</i>	(in)</dt> 
<dd>Interpreter to report results back to.</dd> 
<dt>const char	<i>*name</i>	(in)</dt> 
<dd>Name of the new tree. Can be qualified by a namespace.</dd> 
<dt>Blt_Tree	<i>*tokenPtr</i>	(out)</dt> 
<dd>If not NULL, points to location to store the client tree token.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This procedure creates a C-based tree data object and optionally returns a token to it. The arguments are as follows:</p>
<dl> 
<dt><i>interp</i></dt> 
<dd>Interpreter to report results back to. If an error occurs, then interp-&gt;result will contain an error message.</dd> 
<dt><i>name</i></dt> 
<dd>Name of the new tree object. You can think of <i>name</i> as the memory address of the object. It's a unique name that identifies the tree object. No tree object <i>name</i> can already exist. <i>Name</i> can be qualified by a namespace such as <b>fred::myTree</b>. If no namespace qualifier is used, the tree will be created in the current namespace, not the global namespace. If a qualifier is present, the namespace must already exist.</dd> 
<dt><i>tokenPtr</i></dt> 
<dd>Holds the returned token. <i>TokenPtr</i> points to a location where it is stored. Tree tokens are used to work with the tree object. If NULL, no token is allocated. You can later use <b>Tcl_TreeGetToken</b> to obtain a token.</dd>
</dl>
<p>The new tree data object created will initially contain only a root node. You can add new nodes with <b>Blt_TreeCreateNode</b>.</p>
<p>Optionally a token for the tree data object is returned. Tree data objects can be shared. For example, the <b>tree</b> and <b>hiertable</b> commands may be accessing the same tree data object. Each client grabs a token that is associated with the tree. When all tokens are released (see <b>Blt_TreeReleaseToken</b>) the tree data object is automatically destroyed.</p> <h2>RETURNS</h2>
<p>A standard Tcl result is returned. If TCL_ERROR is returned, then <i>interp-&gt;result</i> will contain an error message. The following errors may occur:</p>
<ul> <li>There already exists a tree by the same name as <i>name</i>. You can use <b>Tcl_TreeExists</b> to determine if a tree exists beforehand.</li> <li>The tree name is prefixed by a namespace that doesn't exist. If you qualified the tree name with a namespace, the namespace must exist. Unlike Tcl procs and variables, the namespace is not automatically created for you.</li> <li>Memory can't be allocated for the tree or token.</li>
</ul> <h2>EXAMPLE</h2>
<p>The following example creates a new</p> <pre>
Blt_Tree token;
if (Blt_TreeCreate(interp, &quot;myTree&quot;, &amp;token) != TCL_OK) {
    return TCL_ERROR;
}
printf(&quot;tree is %s\n&quot;, Blt_TreeName(token));</pre>  <h2>KEYWORDS</h2>
<p>Tcl_TreeGetToken, Tcl_TreeExists, Tcl_TreeReleaseToken</p>
