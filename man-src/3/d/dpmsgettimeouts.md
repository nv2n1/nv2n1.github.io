---
title: "dpmsgettimeouts(3)"
name: "dpmsgettimeouts"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpmsgettimeouts/"
description: "DPMSGetTimeouts – retrieves the timeout values used by the X server for DPMS timings"
---

<p>DPMSGetTimeouts – retrieves the timeout values used by the X server for DPMS timings</p> <h2>SYNOPSIS</h2>
<pre><code>cc [ flag ... ] file ... -lXext [ library ... ]
#include &lt;X11/extensions/dpms.h&gt;
Bool DPMSGetTimeouts
(
      Display *display,
      CARD16 *standby,
      CARD16 *suspend,
      CARD16 *off
);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server</dd> 
<dt><i>standby</i></dt> 
<dd>Specifies the current standby timeout in seconds</dd> 
<dt><i>suspend</i></dt> 
<dd>Specifies the current suspend timeout in seconds</dd> 
<dt><i>off</i></dt> 
<dd>Specifies the current off timeout in seconds</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>DPMSGetTimeouts</i> function retrieves the timeout values used by the X server for DPMS timings.</p>
<p>The value <i>standby</i> is the amount of time of inactivity in seconds before standby mode is invoked. A value of zero indicates that this mode has been disabled.</p>
<p>The value <i>suspend</i> is the amount of time of inactivity in seconds before the second level of power savings is invoked. A value of zero indicates that this mode has been disabled.</p>
<p>The value <i>off</i> is the amount of time of inactivity in seconds before the third and final level of power savings is invoked. A value of zero indicates that this mode has been disabled.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>TRUE</dt> 
<dd>The <i>DPMSGetTimeouts</i> function returns TRUE when values are returned.</dd> 
<dt>FALSE</dt> 
<dd>The <i>DPMSGetTimeouts</i> function returns FALSE when no values returned.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dpmscapable/">DPMSCapable</a></b>(3), <b><a href="/docs/linux/man/3-dpmsinfo/">DPMSInfo</a></b>(3), <b><a href="/docs/linux/man/3-dpmssettimeouts/">DPMSSetTimeouts</a></b>(3)</p>
