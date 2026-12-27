---
title: "SDL_hid_get_device_info(3)"
name: "sdl_hid_get_device_info"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hid_get_device_info/"
description: "SDL_hid_get_device_info – Get the device info from a HID device."
---

<p>SDL_hid_get_device_info – Get the device info from a HID device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hidapi.h&gt;
SDL_hid_device_info * SDL_hid_get_device_info(SDL_hid_device *dev);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dev</i></dt> 
<dd>a device handle returned from <b>SDL_hid_open</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the <b>SDL_hid_device_info</b> for this hid_device or NULL on failure; call <b>SDL_GetError</b>() for more information. This struct is valid until the device is closed with <b>SDL_hid_close</b>().</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
