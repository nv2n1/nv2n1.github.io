---
title: "SDL_GetPenDeviceType(3)"
name: "sdl_getpendevicetype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getpendevicetype/"
description: "SDL_GetPenDeviceType – Get the device type of the given pen."
---

<p>SDL_GetPenDeviceType – Get the device type of the given pen.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pen.h&gt;
SDL_PenDeviceType SDL_GetPenDeviceType(SDL_PenID instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>Many platforms do not supply this information, so an app must always be prepared to get an <b>SDL_PEN_DEVICE_TYPE_UNKNOWN</b> result.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the pen instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the device type of the given pen, or <b>SDL_PEN_DEVICE_TYPE_INVALID</b> on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
