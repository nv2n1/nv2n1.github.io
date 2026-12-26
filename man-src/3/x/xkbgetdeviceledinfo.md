---
title: "xkbgetdeviceledinfo(3)"
name: "xkbgetdeviceledinfo"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbgetdeviceledinfo/"
description: "XkbGetDeviceLedInfo – Query the indicator names, maps, and state associated with an LED feedback of an input extension device"
---

<p>XkbGetDeviceLedInfo – Query the indicator names, maps, and state associated with an LED feedback of an input extension device</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbGetDeviceLedInfo (Display
    *dpy, XkbDeviceInfoPtr device_info,
    unsigned int led_class, unsigned int
    led_id, unsigned int which);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>connection to X server</dd> 
<dt><i>device_info</i></dt> 
<dd>structure to update with results</dd> 
<dt><i>led_class</i></dt> 
<dd>LED feedback class assigned by input extension</dd> 
<dt><i>led_id</i></dt> 
<dd>LED feedback ID assigned by input extension</dd> 
<dt><i>which</i></dt> 
<dd>mask indicating desired information</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbGetDeviceLedInfo</i> queries the server for the desired LED information for the feedback specified by <i>led_class</i> and <i>led_id</i> for the X input extension device indicated by <i>device_spec-&gt;device_info</i> and waits for a reply. If successful, <i>XkbGetDeviceLedInfo</i> backfills the relevant fields of <i>device_info</i> as determined by <i>which</i> with the results and returns Success. Valid values for <i>which</i> are the inclusive OR of any of XkbXI_IndicatorNamesMask, XkbXI_IndicatorMapsMask, and XkbXI_IndicatorStateMask.</p>
<p>The fields of <i>device_info</i> that are filled in when this request succeeds are <i>name, type, supported,</i> and <i>unsupported,</i> and portions of the <i>leds</i> structure corresponding to <i>led_class</i> and <i>led_id</i> as indicated by the bits set in <i>which.</i> The <i>device_info-&gt;leds</i> vector is allocated if necessary and <i>sz_leds</i> and <i>num_leds</i> filled in. The <i>led_class, led_id</i> and <i>phys_indicators</i> fields of the <i>device_info-&gt;leds</i> entry corresponding to <i>led_class</i> and <i>led_id</i> are always filled in.</p>
<p>If <i>which</i> contains XkbXI_IndicatorNamesMask, the <i>names_present</i> and <i>names</i> fields of the <i>device_info-&gt;leds</i> structure corresponding to <i>led_class</i> and <i>led_id</i> are updated, if <i>which</i> contains XkbXI_IndicatorStateMask, the corresponding <i>state</i> field is updated, and if <i>which</i> contains XkbXI_IndicatorMapsMask, the <i>maps_present</i> and <i>maps</i> fields are updated.</p>
<p>If a compatible version of Xkb is not available in the server or the Xkb extension has not been properly initialized, <i>XkbGetDeviceLedInfo</i> returns BadAccess. If allocation errors occur, a BadAlloc status is returned. If the device has no indicators, a BadMatch error is returned. If <i>ledClass</i> or <i>ledID</i> have illegal values, a BadValue error is returned. If they have legal values but do not specify a feedback that contains LEDs and is associated with the specified device, a BadMatch error is returned.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAccess</b></dt> 
<dd>The Xkb extension has not been properly initialized</dd> 
<dt><b>BadAlloc</b></dt> 
<dd>Unable to allocate storage</dd> 
<dt><b>BadMatch</b></dt> 
<dd>A compatible version of Xkb was not available in the server or an argument has correct type and range, but is otherwise invalid</dd> 
<dt><b>BadValue</b></dt> 
<dd>An argument is out of range</dd>
</dl>
