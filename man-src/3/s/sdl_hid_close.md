---
title: "SDL_hid_close(3)"
name: "sdl_hid_close"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hid_close/"
description: "SDL_hid_close – Close a HID device."
---

<p>SDL_hid_close – Close a HID device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hidapi.h&gt;
int SDL_hid_close(SDL_hid_device *dev);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dev</i></dt> 
<dd>a device handle returned from <b>SDL_hid_open</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns 0 on success or a negative error code on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
