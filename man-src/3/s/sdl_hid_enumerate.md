---
title: "SDL_hid_enumerate(3)"
name: "sdl_hid_enumerate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hid_enumerate/"
description: "SDL_hid_enumerate – Enumerate the HID Devices."
---

<p>SDL_hid_enumerate – Enumerate the HID Devices.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hidapi.h&gt;
SDL_hid_device_info * SDL_hid_enumerate(unsigned short vendor_id, unsigned short product_id);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns a linked list of all the HID devices attached to the system which match vendor_id and product_id. If <b>vendor_id</b> is set to 0 then any vendor matches. If <b>product_id</b> is set to 0 then any product matches. If <b>vendor_id</b> and <b>product_id</b> are both set to 0, then all HID devices will be returned.</p>
<p>By default SDL will only enumerate controllers, to reduce risk of hanging or crashing on bad drivers, but <b>SDL_HINT_HIDAPI_ENUMERATE_ONLY_CONTROLLERS</b> can be set to &quot;0&quot; to enumerate all HID devices.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>vendor_id</i></dt> 
<dd>the Vendor ID (VID) of the types of device to open, or 0 to match any vendor.</dd> 
<dt><i>product_id</i></dt> 
<dd>the Product ID (PID) of the types of device to open, or 0 to match any product.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to a linked list of type <b>SDL_hid_device_info</b>, containing information about the HID devices attached to the system, or NULL in the case of failure. Free this linked list by calling <b>SDL_hid_free_enumeration</b>().</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_hid_device_change_count</b>(3)</p>
