---
title: "SDL_hid_get_report_descriptor(3)"
name: "sdl_hid_get_report_descriptor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hid_get_report_descriptor/"
description: "SDL_hid_get_report_descriptor – Get a report descriptor from a HID device."
---

<p>SDL_hid_get_report_descriptor – Get a report descriptor from a HID device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hidapi.h&gt;
int SDL_hid_get_report_descriptor(SDL_hid_device *dev, unsigned char *buf, size_t buf_size);</code></pre><h2>DESCRIPTION</h2>
<p>User has to provide a preallocated buffer where descriptor will be copied to. The recommended size for a preallocated buffer is 4096 bytes.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dev</i></dt> 
<dd>a device handle returned from <b>SDL_hid_open</b>().  </dd> 
<dt><i>buf</i></dt> 
<dd>the buffer to copy descriptor into.</dd> 
<dt><i>buf_size</i></dt> 
<dd>the size of the buffer in bytes.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes actually copied or -1 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
