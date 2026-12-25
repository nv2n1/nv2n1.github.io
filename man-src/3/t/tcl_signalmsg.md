---
title: "tcl_signalmsg(3)"
name: "tcl_signalmsg"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_signalmsg/"
description: "Tcl_SignalId, Tcl_SignalMsg – Convert signal codes"
---

<p>Tcl_SignalId, Tcl_SignalMsg – Convert signal codes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
const char *
Tcl_SignalId(sig)
const char *
Tcl_SignalMsg(sig)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int <i>sig</i> (in)</dt> 
<dd>A POSIX signal number such as <b>SIGPIPE</b>.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_SignalId</b> and <b>Tcl_SignalMsg</b> return a string representation of the provided signal number (<i>sig</i>). <b>Tcl_SignalId</b> returns a machine-readable textual identifier such as “SIGPIPE”. <b>Tcl_SignalMsg</b> returns a human-readable string such as “bus error”. The strings returned by these functions are statically allocated and the caller must not free or modify them.</p>
 <h2>KEYWORDS</h2>
<p>signals, signal numbers</p>
