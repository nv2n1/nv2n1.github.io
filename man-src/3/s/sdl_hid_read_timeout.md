---
title: "SDL_hid_read_timeout(3)"
name: "sdl_hid_read_timeout"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hid_read_timeout/"
description: "SDL_hid_read_timeout – Read an Input report from a HID device with timeout."
---

<p>SDL_hid_read_timeout – Read an Input report from a HID device with timeout.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hidapi.h&gt;
int SDL_hid_read_timeout(SDL_hid_device *dev, unsigned char *data, size_t length, int milliseconds);</code></pre><h2>DESCRIPTION</h2>
<p>Input reports are returned to the host through the INTERRUPT IN endpoint. The first byte will contain the Report number if the device uses numbered reports.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dev</i></dt> 
<dd>a device handle returned from <b>SDL_hid_open</b>().  </dd> 
<dt><i>data</i></dt> 
<dd>a buffer to put the read data into.</dd> 
<dt><i>length</i></dt> 
<dd>the number of bytes to read. For devices with multiple reports, make sure to read an extra byte for the report number.</dd> 
<dt><i>milliseconds</i></dt> 
<dd>timeout in milliseconds or -1 for blocking wait.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the actual number of bytes read and -1 on on failure; call <b>SDL_GetError</b>() for more information. If no packet was available to be read within the timeout period, this function returns 0.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
