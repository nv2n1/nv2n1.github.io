---
title: "SDL_hid_get_properties(3)"
name: "sdl_hid_get_properties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hid_get_properties/"
description: "SDL_hid_get_properties – Get the properties associated with an SDL_hid_device."
---

<p>SDL_hid_get_properties – Get the properties associated with an <b>SDL_hid_device</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hidapi.h&gt;
SDL_PropertiesID SDL_hid_get_properties(SDL_hid_device *dev);</code></pre><h2>DESCRIPTION</h2>
<p>The following read-only properties are provided by SDL:</p>
<p>• <b>SDL_PROP_HIDAPI_LIBUSB_DEVICE_HANDLE_POINTER</b>: the libusb_device_handle associated with the device, if it was opened using libusb.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dev</i></dt> 
<dd>a device handle returned from <b>SDL_hid_open</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid property ID on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
