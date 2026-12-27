---
title: "SDL_hid_get_feature_report(3)"
name: "sdl_hid_get_feature_report"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hid_get_feature_report/"
description: "SDL_hid_get_feature_report – Get a feature report from a HID device."
---

<p>SDL_hid_get_feature_report – Get a feature report from a HID device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hidapi.h&gt;
int SDL_hid_get_feature_report(SDL_hid_device *dev, unsigned char *data, size_t length);</code></pre><h2>DESCRIPTION</h2>
<p>Set the first byte of <b>data</b> to the Report ID of the report to be read. Make sure to allow space for this extra byte in <b>data</b>. Upon return, the first byte will still contain the Report ID, and the report data will start in data[1].</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dev</i></dt> 
<dd>a device handle returned from <b>SDL_hid_open</b>().  </dd> 
<dt><i>data</i></dt> 
<dd>a buffer to put the read data into, including the Report ID. Set the first byte of <b>data</b> to the Report ID of the report to be read, or set it to zero if your device does not use numbered reports.</dd> 
<dt><i>length</i></dt> 
<dd>the number of bytes to read, including an extra byte for the report ID. The buffer can be longer than the actual report.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes read plus one for the report ID (which is still in the first byte), or -1 on on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
