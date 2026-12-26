---
title: "xkbsetautorepeatrate(3)"
name: "xkbsetautorepeatrate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbsetautorepeatrate/"
description: "XkbSetAutoRepeatRate – Sets the attributes of the RepeatKeys control for a keyboard device"
---

<p>XkbSetAutoRepeatRate – Sets the attributes of the RepeatKeys control for a keyboard device</p> <h2>SYNOPSIS</h2>
<pre><code>Bool XkbSetAutoRepeatRate (Display
    *display, unsigned int device_spec,
    unsigned int timeout, unsigned int
    interval);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>connection to X server</dd> 
<dt><i>device_spec</i></dt> 
<dd>device to configure, or XkbUseCoreKbd</dd> 
<dt><i>timeout</i></dt> 
<dd>initial delay, ms</dd> 
<dt><i>interval</i></dt> 
<dd>delay between repeats, ms</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The core protocol allows only control over whether or not the entire keyboard or individual keys should auto-repeat when held down. RepeatKeys is a boolean control that extends this capability by adding control over the delay until a key begins to repeat and the rate at which it repeats. RepeatKeys is coupled with the core auto-repeat control: when RepeatKeys is enabled or disabled, the core auto-repeat is enabled or disabled and vice versa.</p>
<p>Auto-repeating keys are controlled by two attributes. The first, <i>timeout,</i> is the delay after the initial press of an auto-repeating key and the first generated repeat event. The second, <i>interval,</i> is the delay between all subsequent generated repeat events. As with all boolean controls, configuring the attributes that determine how the control operates does not automatically enable the control as a whole.</p>
<p><i>XkbSetAutoRepeatRate</i> sends a request to the X server to configure the AutoRepeat control attributes to the values specified in <i>timeout</i> and <i>interval.</i></p>
<p><i>XkbSetAutoRepeatRate</i> does not wait for a reply; it normally returns True. Specifying a zero value for either <i>timeout</i> or <i>interval</i> causes the server to generate a BadValue protocol error. If a compatible version of the Xkb extension is not available in the server, <i>XkbSetAutoRepeatRate</i> returns False.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>True</dt> 
<dd>The <i>XkbSetAutoRepeatRate</i> function returns True normally.</dd> 
<dt>False</dt> 
<dd>The <i>XkbSetAutoRepeatRate</i> function returns False if a compatible version of the Xkb extension is not available in the server.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadValue</b></dt> 
<dd>An argument is out of range</dd>
</dl>
