---
title: "tk_strictmotif(3)"
name: "tk_strictmotif"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_strictmotif/"
description: "Tk_StrictMotif – Return value of tk_strictMotif variable"
---

<p>Tk_StrictMotif – Return value of tk_strictMotif variable</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
int
Tk_StrictMotif(tkwin)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This procedure returns the current value of the <b>tk_strictMotif</b> variable in the interpreter associated with <i>tkwin</i>'s application. The value is returned as an integer that is either 0 or 1. 1 means that strict Motif compliance has been requested, so anything that is not part of the Motif specification should be avoided. 0 means that “Motif-like” is good enough, and extra features are welcome.</p>
<p>This procedure uses a link to the Tcl variable to provide much faster access to the variable's value than could be had by calling <b>Tcl_GetVar</b>.</p> <h2>KEYWORDS</h2>
<p>Motif compliance, tk_strictMotif variable</p>
