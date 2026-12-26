---
title: "xkbgetnameddeviceindicator(3)"
name: "xkbgetnameddeviceindicator"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbgetnameddeviceindicator/"
description: "XkbGetNamedIndicator – Look up the indicator map and other information for an indicator by name"
---

<p>XkbGetNamedIndicator – Look up the indicator map and other information for an indicator by name</p> <h2>SYNOPSIS</h2>
<pre><code>Bool XkbGetNamedDeviceIndicator (Display
    *dpy, unsigned int dev_spec,
    unsigned int led_class, unsigned int
    led_id, Atom name, int
    *ndx_rtrn, Bool *state_rtrn,
    XkbIndicatorMapPtr map_rtrn, Bool
    *real_rtrn);
Bool XkbGetNamedIndicator (Display
    *dpy, Atom name, int
    *ndx_rtrn, Bool *state_rtrn,
    XkbIndicatorMapPtr map_rtrn, Bool
    *real_rtrn);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>connection to the X server</dd> 
<dt><i>dev_spec</i></dt> 
<dd>keyboard device ID, or XkbUseCoreKbd</dd> 
<dt><i>led_class</i></dt> 
<dd>feedback class, or XkbDfltXIClass</dd> 
<dt><i>led_id</i></dt> 
<dd>feedback ID, or XkbDfltXIId</dd> 
<dt><i>name</i></dt> 
<dd>name of the indicator to be retrieved</dd> 
<dt><i>ndx_rtrn</i></dt> 
<dd>backfilled with the index of the retrieved indicator</dd> 
<dt><i>state_rtrn</i></dt> 
<dd>backfilled with the current state of the retrieved indicator</dd> 
<dt><i>map_rtrn</i></dt> 
<dd>backfilled with the mapping for the retrieved indicator</dd> 
<dt><i>real_rtrn</i></dt> 
<dd>backfilled with True if the named indicator is real (physical)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Xkb also allows applications to refer to indicators by name. Use <i>XkbGetNames</i> to get the indicator names. Using names eliminates the need for hard-coding bitmask values for particular keyboards. For example, instead of using vendor-specific constants such as WSKBLed_ScrollLock mask on Digital workstations or XLED_SCROLL_LOCK on Sun workstations, you can instead use <i>XkbGetNamedDeviceIndicator</i> to look up information on the indicator named &quot;Scroll Lock.&quot;</p>
<p>If the device specified by <i>device_spec</i> has an indicator named <i>name</i>, <i>XkbGetNamedDeviceIndicator</i> returns True and populates the rest of the parameters with information about the indicator. Otherwise, <i>XkbGetNamedDeviceIndicator</i> returns False.</p>
<p>The <i>ndx_rtrn</i> field returns the zero-based index of the named indicator. This index is the bit position to use in any function call that requires a mask of indicator bits, as well as the indicator's index into the XkbIndicatorRec array of indicator maps. <i>state_rtrn</i> returns the current state of the named indicator (True = on, False = off). <i>map_rtrn</i> returns the indicator map for the named indicator. In addition, if the indicator is mapped to a physical LED, the <i>real_rtrn</i> parameter is set to True.</p>
<p>Each of the &quot; <i>_rtrn</i> &quot; arguments is optional; you can pass NULL for any unneeded &quot; <i>_rtrn</i> &quot; arguments.</p>

<p><i>XkbGetNamedIndicator</i> is a convenience function that calls <i>XkbGetNamedDeviceIndicator</i> with a <i>device_spec</i> of <b>XkbUseCoreKbd</b>, a <i>led_class</i> of <b>XkbDfltXIClass</b>, and a <i>led_id</i> of <b>XkbDfltXIId</b>. It returns the return value from <i>XkbGetNamedDeviceIndicator</i>.</p>
 <h2>RETURN VALUES</h2>
<dl> 
<dt>True</dt> 
<dd>The <i>XkbGetNamedIndicator</i> and <i>XkbGetNamedDeviceIndicator</i> functions return True if the device specified by <i>device_spec</i> has an indicator named <i>name</i>.</dd> 
<dt>False</dt> 
<dd>The <i>XkbGetNamedIndicator</i> and <i>XkbGetNamedDeviceIndicator</i> functions return False if the device specified by <i>device_spec</i> does not have an indicator named <i>name</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkbgetnames/">XkbGetNames</a></b>(3)</p>
