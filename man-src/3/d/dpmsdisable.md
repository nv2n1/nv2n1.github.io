---
title: "dpmsdisable(3)"
name: "dpmsdisable"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpmsdisable/"
description: "DPMSDisable – disables DPMS on the specified display"
---

<p>DPMSDisable – disables DPMS on the specified display</p> <h2>SYNOPSIS</h2>
<pre><code>cc [ flag ... ] file ... -lXext [ library ... ]
#include &lt;X11/extensions/dpms.h&gt;
Status DPMSDisable ( Display *display );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>DPMSDisable</i> function disables Display Power Management Signaling (DPMS) on the specified display. When disabled, DPMS sets the display to DPMSModeOn. If <i>DPMSDisable</i> is invoked on a display with DPMS already disabled or on a display which does not support DPMS, no change is made and no error is returned.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>TRUE</dt> 
<dd>The <i>DPMSDisable</i> function always returns TRUE.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dpmscapable/">DPMSCapable</a></b>(3), <b><a href="/docs/linux/man/3-dpmsenable/">DPMSEnable</a></b>(3)</p>
