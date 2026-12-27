---
title: "SDL_GetTouchDeviceType(3)"
name: "sdl_gettouchdevicetype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gettouchdevicetype/"
description: "SDL_GetTouchDeviceType – Get the type of the given touch device."
---

<p>SDL_GetTouchDeviceType – Get the type of the given touch device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_touch.h&gt;
SDL_TouchDeviceType SDL_GetTouchDeviceType(SDL_TouchID touchID);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>touchID</i></dt> 
<dd>the ID of a touch device.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns touch device type.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
