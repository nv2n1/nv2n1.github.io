---
title: "SDL_hid_open(3)"
name: "sdl_hid_open"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hid_open/"
description: "SDL_hid_open – Open a HID device using a Vendor ID (VID), Product ID (PID) and optionally a serial number."
---

<p>SDL_hid_open – Open a HID device using a Vendor ID (VID), Product ID (PID) and optionally a serial number.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hidapi.h&gt;
SDL_hid_device * SDL_hid_open(unsigned short vendor_id, unsigned short product_id, const wchar_t *serial_number);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>serial_number</b> is NULL, the first device with the specified VID and PID is opened.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>vendor_id</i></dt> 
<dd>the Vendor ID (VID) of the device to open.</dd> 
<dt><i>product_id</i></dt> 
<dd>the Product ID (PID) of the device to open.</dd> 
<dt><i>serial_number</i></dt> 
<dd>the Serial Number of the device to open (Optionally NULL).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to a <b>SDL_hid_device</b> object on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
