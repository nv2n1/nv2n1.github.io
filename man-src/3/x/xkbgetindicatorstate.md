---
title: "xkbgetindicatorstate(3)"
name: "xkbgetindicatorstate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbgetindicatorstate/"
description: "XkbGetIndicatorState – Obtains the current state of the keyboard indicators"
---

<p>XkbGetIndicatorState – Obtains the current state of the keyboard indicators</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbGetIndicatorState (Display
    *display, unsigned int device_spec,
    unsigned int state_return);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>connection to the X server</dd> 
<dt><i>device_spec</i></dt> 
<dd>device ID, or XkbUseCoreKbd</dd> 
<dt><i>state_return</i></dt> 
<dd>backfilled with a mask of the indicator state</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Xkb allows applications to obtain information about indicators using two different methods. The first method, which is similar to the core X implementation, uses a mask to specify the indicators. The second method, which is more suitable for applications concerned with interoperability, uses indicator names. The correspondence between the indicator name and the bit position in masks is as follows: one of the parameters returned from <i>XkbGetNamedIndicators</i> is an index that is the bit position to use in any function call that requires a mask of indicator bits, as well as the indicator's index into the XkbIndicatorRec array of indicator maps.</p>
<p><i>XkbGetIndicatorState</i> queries the <i>display</i> for the state of the indicators on the device specified by the <i>device_spec.</i> For each indicator that is &quot;turned on&quot; on the device, the associated bit is set in <i>state_return.</i> If a compatible version of the Xkb extension is not available in the server, <i>XkbGetIndicatorState</i> returns a BadMatch error. Otherwise, it sends the request to the X server, places the state of the indicators into <i>state_return,</i> and returns Success. Thus the value reported by <i>XkbGetIndicatorState</i> is identical to the value reported by the core protocol.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadMatch</b></dt> 
<dd>A compatible version of Xkb was not available in the server or an argument has correct type and range, but is otherwise invalid</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>XkbGetNamedIndicators</b>(3)</p>
