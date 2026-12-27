---
title: "SDL_hid_send_feature_report(3)"
name: "sdl_hid_send_feature_report"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hid_send_feature_report/"
description: "SDL_hid_send_feature_report – Send a Feature report to the device."
---

<p>SDL_hid_send_feature_report – Send a Feature report to the device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hidapi.h&gt;
int SDL_hid_send_feature_report(SDL_hid_device *dev, const unsigned char *data, size_t length);</code></pre><h2>DESCRIPTION</h2>
<p>Feature reports are sent over the Control endpoint as a Set_Report transfer. The first byte of <b>data</b> must contain the Report ID. For devices which only support a single report, this must be set to 0x0. The remaining bytes contain the report data. Since the Report ID is mandatory, calls to <b>SDL_hid_send_feature_report</b>() will always contain one more byte than the report contains. For example, if a hid report is 16 bytes long, 17 bytes must be passed to <b>SDL_hid_send_feature_report</b>(): the Report ID (or 0x0, for devices which do not use numbered reports), followed by the report data (16 bytes). In this example, the length passed in would be 17.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dev</i></dt> 
<dd>a device handle returned from <b>SDL_hid_open</b>().  </dd> 
<dt><i>data</i></dt> 
<dd>the data to send, including the report number as the first byte.</dd> 
<dt><i>length</i></dt> 
<dd>the length in bytes of the data to send, including the report number.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the actual number of bytes written and -1 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
