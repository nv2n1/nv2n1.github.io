---
title: "dpmsenable(3)"
name: "dpmsenable"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpmsenable/"
description: "DPMSEnable – enables DPMS on the specified display"
---

<p>DPMSEnable – enables DPMS on the specified display</p> <h2>SYNOPSIS</h2>
<pre><code>cc [ flag ... ] file ... -lXext [ library ... ]
#include &lt;X11/extensions/dpms.h&gt;
Status DPMSEnable ( Display *display );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>DPMSEnable</i> function enables Display Power Management Signaling (DPMS) on the specified <i>display.</i> When DPMS is enabled, DPMS will use the currently saved timeout values. It will trigger the appropriate DPMS power level based on the timeout values. Refer to <i>DPMSSetTimeouts.</i> All physical screens are affected by <i>DPMSEnable</i> at the same time.</p>
<p>If <i>DPMSEnable</i> is invoked on a display which has DPMS already enabled, or on a display which does not support DPMS, no change is made and no error is returned.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>TRUE</dt> 
<dd>The <i>DPMSEnable</i> function always returns TRUE.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dpmscapable/">DPMSCapable</a></b>(3), <b><a href="/docs/linux/man/3-dpmsdisable/">DPMSDisable</a></b>(3), <b><a href="/docs/linux/man/3-dpmsgettimeouts/">DPMSGetTimeouts</a></b>(3), <b><a href="/docs/linux/man/3-dpmssettimeouts/">DPMSSetTimeouts</a></b>(3)</p>
