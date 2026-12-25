---
title: "tcl_init(3)"
name: "tcl_init"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_init/"
description: "Tcl_Init – find and source initialization script"
---

<p>Tcl_Init – find and source initialization script</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_Init(interp)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter to initialize.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_Init</b> is a helper procedure that finds and <b>source</b>s the <b>init.tcl</b> script, which should exist somewhere on the Tcl library path.</p>
<p><b>Tcl_Init</b> is typically called from <b>Tcl_AppInit</b> procedures.</p>
 <h2>SEE ALSO</h2>
<p>Tcl_AppInit, Tcl_Main</p>
 <h2>KEYWORDS</h2>
<p>application, initialization, interpreter</p>
