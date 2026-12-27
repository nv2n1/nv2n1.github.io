---
title: "SDL_hid_set_nonblocking(3)"
name: "sdl_hid_set_nonblocking"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hid_set_nonblocking/"
description: "SDL_hid_set_nonblocking – Set the device handle to be non-blocking."
---

<p>SDL_hid_set_nonblocking – Set the device handle to be non-blocking.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hidapi.h&gt;
int SDL_hid_set_nonblocking(SDL_hid_device *dev, int nonblock);</code></pre><h2>DESCRIPTION</h2>
<p>In non-blocking mode calls to <b>SDL_hid_read</b>() will return immediately with a value of 0 if there is no data to be read. In blocking mode, <b>SDL_hid_read</b>() will wait (block) until there is data to read before returning.</p>
<p>Nonblocking can be turned on and off at any time.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dev</i></dt> 
<dd>a device handle returned from <b>SDL_hid_open</b>().  </dd> 
<dt><i>nonblock</i></dt> 
<dd>enable or not the nonblocking reads - 1 to enable nonblocking - 0 to disable nonblocking.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns 0 on success or a negative error code on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
