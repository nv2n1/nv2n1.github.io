---
title: "dpmsforcelevel(3)"
name: "dpmsforcelevel"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpmsforcelevel/"
description: "DPMSForceLevel – forces a DPMS capable display into the specified power level"
---

<p>DPMSForceLevel – forces a DPMS capable display into the specified power level</p> <h2>SYNOPSIS</h2>
<pre><code>cc [ flag ... ] file ... -lXext [ library ... ]
#include &lt;X11/extensions/dpms.h&gt;
Status DPMSForceLevel ( Display *display, CARD16 level );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server</dd> 
<dt><i>level</i></dt> 
<dd>Specifies the level to force power to</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>DPMSForceLevel</i> function forces a DPMS capable display into the specified power level. The <i>level</i> must be one of following four states: DPMSModeOn, DPMSModeStandby, DPMSModeSuspend, or DPMSModeOff. Values other than these will result in a BadValue error. If DPMS is disabled on the display, trying to set the power level on the display will result in a BadMatch protocol error.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>TRUE</dt> 
<dd>The <i>DPMSForceLevel</i> function always returns TRUE.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt>BadValue</dt> 
<dd>A level other than DPMSModeOn, DPMSModeStandby, DPMSModeSuspend, or DPMSModeOff was specified.</dd> 
<dt><small>BadMatch</small></dt> 
<dd>DPMS is disabled on the specified display.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dpmscapable/">DPMSCapable</a></b>(3), <b><a href="/docs/linux/man/3-dpmsinfo/">DPMSInfo</a></b>(3), <b><a href="/docs/linux/man/3-dpmsgettimeouts/">DPMSGetTimeouts</a></b>(3), <b><a href="/docs/linux/man/3-dpmssettimeouts/">DPMSSetTimeouts</a></b>(3)</p>
