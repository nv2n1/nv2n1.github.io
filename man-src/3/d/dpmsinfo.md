---
title: "dpmsinfo(3)"
name: "dpmsinfo"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpmsinfo/"
description: "DPMSInfo – returns information about the current DPMS state"
---

<p>DPMSInfo – returns information about the current DPMS state</p> <h2>SYNOPSIS</h2>
<pre><code>cc [ flag ... ] file ... -lXext [ library ... ]
#include &lt;X11/extensions/dpms.h&gt;
Status DPMSInfo
(
      Display *display,
      CARD16 *power_level,
      BOOL *state
);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server</dd> 
<dt><i>power_level</i></dt> 
<dd>Specifies the current power level</dd> 
<dt><i>state</i></dt> 
<dd>Specifies the current DPMS state</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>DPMSInfo</i> function returns information about the current Display Power Management Signaling (DPMS) state. The <i>state</i> return parameter indicates whether or not DPMS is enabled (TRUE) or disabled (FALSE). The <i>power_level</i> return parameter indicates the current power level (one of DPMSModeOn, DPMSModeStandby, DPMSModeSuspend, or DPMSModeOff.)</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>TRUE</dt> 
<dd>The <i>DPMSInfo</i> function returns TRUE, if values are returned.</dd> 
<dt>FALSE</dt> 
<dd>The <i>DPMSInfo</i> function returns FALSE, if no values are returned.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dpmsenable/">DPMSEnable</a></b>(3)</p>
