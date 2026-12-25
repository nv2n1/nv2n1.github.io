---
title: "tcl_sourcercfile(3)"
name: "tcl_sourcercfile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_sourcercfile/"
description: "Tcl_SourceRCFile – source the Tcl rc file"
---

<p>Tcl_SourceRCFile – source the Tcl rc file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
void
Tcl_SourceRCFile(interp)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Tcl interpreter to source rc file into.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_SourceRCFile</b> is used to source the Tcl rc file at startup. It is typically invoked by Tcl_Main or Tk_Main. The name of the file sourced is obtained from the global variable <b>tcl_rcFileName</b> in the interpreter given by <i>interp</i>. If this variable is not defined, or if the file it indicates cannot be found, no action is taken.</p>
 <h2>KEYWORDS</h2>
<p>application-specific initialization, main program, rc file</p>
