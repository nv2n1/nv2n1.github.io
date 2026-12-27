---
title: "SDL_hid_open_path(3)"
name: "sdl_hid_open_path"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hid_open_path/"
description: "SDL_hid_open_path – Open a HID device by its path name."
---

<p>SDL_hid_open_path – Open a HID device by its path name.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hidapi.h&gt;
SDL_hid_device * SDL_hid_open_path(const char *path);</code></pre><h2>DESCRIPTION</h2>
<p>The path name be determined by calling <b>SDL_hid_enumerate</b>(), or a platform-specific path name can be used (eg: /dev/hidraw0 on Linux).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>path</i></dt> 
<dd>the path name of the device to open.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to a <b>SDL_hid_device</b> object on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
