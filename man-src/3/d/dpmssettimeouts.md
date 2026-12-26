---
title: "dpmssettimeouts(3)"
name: "dpmssettimeouts"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpmssettimeouts/"
description: "DPMSSetTimeouts – permits applications to set the timeout values used by the X server for DPMS timings"
---

<p>DPMSSetTimeouts – permits applications to set the timeout values used by the X server for DPMS timings</p> <h2>SYNOPSIS</h2>
<pre><code>cc [ flag ... ] file ... -lXext [ library ... ]
#include &lt;X11/extensions/dpms.h&gt;
Status DPMSSetTimeouts
(
      Display *display,
      CARD16 standby,
      CARD16 suspend,
      CARD16 off
);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server</dd> 
<dt><i>standby</i></dt> 
<dd>Specifies the new standby timeout in seconds</dd> 
<dt><i>suspend</i></dt> 
<dd>Specifies the new suspend timeout in seconds</dd> 
<dt><i>off</i></dt> 
<dd>Specifies the new off timeout in seconds</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The DPMSSetTimeouts function permits applications to set the timeout values used by the X server for Display Power Management Signaling (DPMS) timings.</p>
<p>The value <i>standby</i> is the amount of inactivity time, in seconds, before standby mode is invoked. The actual effects of this mode are dependent on the characteristics of the monitor and frame buffer card. Standby mode is implemented by shutting off the horizontal sync signal, and pulsing the vertical sync signal. Standby mode provides the quickest monitor recovery time. Note also that many monitors implement this mode identical to suspend mode. A value of zero disables the standby mode.</p>
<p>The value <i>suspend</i> is the amount of time of inactivity, in seconds, before the second level of power savings is invoked. Suspend mode's physical and electrical characteristics are implementation defined. For DPMS compliant hardware, setting the suspend mode is implemented by pulsing the horizontal sync signal and shutting off the vertical sync signal. In general, suspend mode recovery is considered to be slower than standby mode, but faster than off mode. However it may vary from monitor to monitor. As noted above, many monitors implement this mode identical to the standby mode. A value of zero disables this mode.</p>
<p>The value <i>off</i> is the amount of time of inactivity, in seconds, before the third and final level of power savings is invoked. Off mode's physical and electrical characteristics are implementation defined. In DPMS compliant hardware, it is implemented by shutting off both horizontal and vertical sync signals, resulting in powering down of the monitor. Recovery time is implementation dependent. Usually the recovery time is very close to the power-up time of the monitor. A value of zero disables this mode.</p>
<p>Chronologically, <i>standby</i> mode occurs before or simultaneously with <i>suspend</i> mode, and <i>suspend</i> mode must occur before or simultaneously with <i>off</i> mode. Therefore, non-zero mode timeout values must be greater than or equal to the timeout values of earlier modes. If inconsistent values are supplied, a BadValue error will result.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>TRUE</dt> 
<dd>The <i>DPMSSetTimeouts</i> function returns TRUE when the function has succeeded.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><small>BadValue</small></dt> 
<dd>An argument is out of range.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dpmscapable/">DPMSCapable</a></b>(3), <b><a href="/docs/linux/man/3-dpmsinfo/">DPMSInfo</a></b>(3), <b><a href="/docs/linux/man/3-dpmsgettimeouts/">DPMSGetTimeouts</a></b>(3)</p>
