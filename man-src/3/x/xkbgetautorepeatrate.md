---
title: "xkbgetautorepeatrate(3)"
name: "xkbgetautorepeatrate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbgetautorepeatrate/"
description: "XkbGetAutoRepeatRate – Gets the current attributes of the RepeatKeys control for a keyboard device"
---

<p>XkbGetAutoRepeatRate – Gets the current attributes of the RepeatKeys control for a keyboard device</p> <h2>SYNOPSIS</h2>
<pre><code>Bool XkbGetAutoRepeatRate (Display
    *display, unsigned int device_spec,
    unsigned int *timeout_rtrn, unsigned int
    *interval_rtrn);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>connection to X server</dd> 
<dt><i>device_spec</i></dt> 
<dd>desired device ID, or XkbUseCoreKbd</dd> 
<dt><i>timeout_rtrn</i></dt> 
<dd>backfilled with initial repeat delay, ms</dd> 
<dt><i>interval_rtrn</i></dt> 
<dd>backfilled with subsequent repeat delay, ms</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The core protocol allows only control over whether or not the entire keyboard or individual keys should auto-repeat when held down. RepeatKeys is a boolean control that extends this capability by adding control over the delay until a key begins to repeat and the rate at which it repeats. RepeatKeys is coupled with the core auto-repeat control: when RepeatKeys is enabled or disabled, the core auto-repeat is enabled or disabled and vice versa.</p>
<p>Auto-repeating keys are controlled by two attributes. The first, <i>timeout,</i> is the delay after the initial press of an auto-repeating key and the first generated repeat event. The second, <i>interval,</i> is the delay between all subsequent generated repeat events. As with all boolean controls, configuring the attributes that determine how the control operates does not automatically enable the control as a whole.</p>
<p><i>XkbGetAutoRepeatRate</i> queries the server for the current values of the RepeatControls control attributes, backfills <i>timeout_rtrn</i> and <i>interval_rtrn</i> with them, and returns True. If a compatible version of the Xkb extension is not available in the server <i>XkbGetAutoRepeatRate</i> returns False.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>True</dt> 
<dd>The XkbGetAutoRepeatRate function returns True if a compatible version of the Xkb extension is available in the server.</dd> 
<dt>False</dt> 
<dd>The XkbGetAutoRepeatRate function returns False if a compatible version of the Xkb extension is not available in the server.</dd>
</dl>
