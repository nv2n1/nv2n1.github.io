---
title: "xkbsetnameddeviceindicator(3)"
name: "xkbsetnameddeviceindicator"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbsetnameddeviceindicator/"
description: "XkbSetNamedIndicator – Names an indicator if it is not already named; toggles the state of the indicator; sets the indicator to a specified state and sets the indicator map for the indicator"
---

<p>XkbSetNamedIndicator – Names an indicator if it is not already named; toggles the state of the indicator; sets the indicator to a specified state and sets the indicator map for the indicator</p> <h2>SYNOPSIS</h2>
<pre><code>Bool XkbSetNamedDeviceIndicator (Display
    *dpy, unsigned int device_spec,
    unsigned int led_class, unsigned int
    led_id, Atom name, Bool
    change_state, Bool state, Bool
    create_new, XkbIndicatorMapPtr map);
    Bool XkbSetNamedIndicator (Display *dpy, Atom
    name, Bool change_state, Bool
    state, Bool create_new,
    XkbIndicatorMapPtr map);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>connection to the X server</dd> 
<dt><i>device_spec</i></dt> 
<dd>device ID, or XkbUseCoreKbd</dd> 
<dt><i>led_class</i></dt> 
<dd>feedback class, or XkbDfltXIClass</dd> 
<dt><i>led_id</i></dt> 
<dd>feedback ID, or XkbDfltXIId</dd> 
<dt><i>name</i></dt> 
<dd>name of the indicator to change</dd> 
<dt><i>change_state</i></dt> 
<dd>whether to change the indicator state or not</dd> 
<dt><i>state</i></dt> 
<dd>desired new state for the indicator</dd> 
<dt><i>create_new</i></dt> 
<dd>whether a new indicator with the specified name should be created when necessary</dd> 
<dt><i>map</i></dt> 
<dd>new map for the indicator</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If a compatible version of the Xkb extension is not available in the server, <i>XkbSetNamedDeviceIndicator</i> returns False. Otherwise, it sends a request to the X server to change the indicator specified by <i>name</i> and returns True.</p>
<p>If <i>change_state</i> is True, <i>XkbSetNamedDeviceIndicator</i> tells the server to change the state of the named indicator to the value specified by <i>state</i>. If <i>change_state</i> is False, then <i>state</i> is not used.</p>
<p>If an indicator with the name specified by <i>name</i> does not already exist, the <i>create_new</i> parameter tells the server whether it should create a new named indicator. If <i>create_new</i> is True, the server finds the first indicator that doesn't have a name and gives it the name specified by <i>name</i>. If the optional parameter, <i>map</i>, is not NULL, <i>XkbSetNamedDeviceIndicator</i> tells the server to change the indicator's map to the values specified in <i>map</i>.</p>
<p>In addition, it can also generate XkbIndicatorStateNotify, XkbIndicatorMapNotify, and XkbNamesNotify events.</p>
<p><i>XkbSetNamedIndicator</i> is a convenience function that calls <i>XkbSetNamedDeviceIndicator</i> with a <i>device_spec</i> of <b>XkbUseCoreKbd</b>, a <i>led_class</i> of <b>XkbDfltXIClass</b>, and a <i>led_id</i> of <b>XkbDfltXIId</b>. It returns the return value from <i>XkbSetNamedDeviceIndicator</i>.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>True</dt> 
<dd>The <i>XkbSetNamedIndicator</i> and <i>XkbSetNamedDeviceIndicator</i> functions return True if a compatible version of the Xkb extension is available in the server.</dd> 
<dt>False</dt> 
<dd>The <i>XkbSetNamedIndicator</i> and <i>XkbSetNamedDeviceIndicator</i> functions return False if a compatible version of the Xkb extension is not available in the server.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAtom</b></dt> 
<dd>A name is neither a valid Atom or None</dd> 
<dt><b>BadImplementation</b></dt> 
<dd>Invalid reply from server</dd> 
<dt><b>BadKeyboard</b></dt> 
<dd><i>device_spec</i> does not specify a device with indicators.</dd> 
<dt><b>BadMatch</b></dt> 
<dd><i>led_id</i> is not <b>DfltXIId</b> and does not specify a feedback of the class specified by <i>led_class</i> on the device specified by <i>device_spec</i>.</dd> 
<dt><b>BadValue</b></dt> 
<dd><i>led_class</i> does not specify <b>DfltXIClass</b>, <b>LedFeedbackClass</b>, or <b>KbdFeedbackClass</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>XkbIndicatorMapNotify</b>(3), <b>XkbIndicatorStateNotify</b>(3), <b>XkbNamesNotify</b>(3)</p>
