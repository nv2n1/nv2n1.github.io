---
title: "xkbgetdevicebuttonactions(3)"
name: "xkbgetdevicebuttonactions"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbgetdevicebuttonactions/"
description: "XkbGetDeviceButtonActions – Query the button actions associated with an X Input Extension device"
---

<p>XkbGetDeviceButtonActions – Query the button actions associated with an X Input Extension device</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbGetDeviceButtonActions (Display
    *dpy, XkbDeviceInfoPtr device_info,
    Bool all_buttons, unsigned int
    first_button, unsigned int
    num_buttons);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>connection to X server</dd> 
<dt><i>device_info</i></dt> 
<dd>structure to update with results</dd> 
<dt><i>all_buttons</i></dt> 
<dd>True =&gt; get information for all buttons</dd> 
<dt><i>first_button</i></dt> 
<dd>number of first button for which info is desired</dd> 
<dt><i>num_buttons</i></dt> 
<dd>number of buttons for which info is desired</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbGetDeviceButtonActions</i> queries the server for the desired button information for the device indicated by the <i>device_spec</i> field of <i>device_info</i> and waits for a reply. If successful, <i>XkbGetDeviceButtonActions</i> backfills the button actions <i>(btn_acts</i> field of <i>device_info)</i> for only the requested buttons, updates the <i>name, type, supported,</i> and <i>unsupported</i> fields, and returns Success.</p>
<p><i>all_buttons, first_button</i> and <i>num_buttons</i> specify the device buttons for which actions should be returned. Setting <i>all_buttons</i> to True requests actions for all device buttons; if <i>all_buttons</i> is False, <i>first_button</i> and <i>num_buttons</i> specify a range of buttons for which actions are requested.</p>
<p>If a compatible version of Xkb is not available in the server or the Xkb extension has not been properly initialized, <i>XkbGetDeviceButtonActions</i> returns BadAccess. If allocation errors occur, a BadAlloc status is returned. If the specified device <i>(device_info-&gt;device_spec)</i> is invalid, a BadKeyboard status is returned. If the device has no buttons, a BadMatch status is returned. If <i>first_button</i> and <i>num_buttons</i> specify illegal buttons, a BadValue status is returned.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAccess</b></dt> 
<dd>The Xkb extension has not been properly initialized</dd> 
<dt><b>BadAlloc</b></dt> 
<dd>Unable to allocate storage</dd> 
<dt><b>BadKeyboard</b></dt> 
<dd>The device specified was not a valid core or input extension device</dd> 
<dt><b>BadMatch</b></dt> 
<dd>A compatible version of Xkb was not available in the server or an argument has correct type and range, but is otherwise invalid</dd> 
<dt><b>BadValue</b></dt> 
<dd>An argument is out of range</dd>
</dl>
