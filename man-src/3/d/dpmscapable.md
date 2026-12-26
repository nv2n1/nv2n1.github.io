---
title: "dpmscapable(3)"
name: "dpmscapable"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpmscapable/"
description: "DPMSCapable – returns the DPMS capability of the X server"
---

<p>DPMSCapable – returns the DPMS capability of the X server</p> <h2>SYNOPSIS</h2>
<pre><code>cc [ flag ... ] file ... -lXext [ library ... ]
#include &lt;X11/extensions/dpms.h&gt;
Bool DPMSCapable ( Display *display );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>DPMSCapable</i> function returns the Display Power Management Signaling (DPMS) capability of the X server, either TRUE (capable of DPMS) or FALSE (incapable of DPMS).</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>True</dt> 
<dd>The <i>DPMSCapable</i> function returns True if the X server is capable of DPMS.</dd> 
<dt>False</dt> 
<dd>The <i>DPMSCapable</i> function returns True if the X server is incapable of DPMS.</dd>
</dl>
