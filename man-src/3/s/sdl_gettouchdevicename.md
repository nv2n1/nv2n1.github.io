---
title: "SDL_GetTouchDeviceName(3)"
name: "sdl_gettouchdevicename"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gettouchdevicename/"
description: "SDL_GetTouchDeviceName – Get the touch device name as reported from the driver."
---

<p>SDL_GetTouchDeviceName – Get the touch device name as reported from the driver.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_touch.h&gt;
const char * SDL_GetTouchDeviceName(SDL_TouchID touchID);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>touchID</i></dt> 
<dd>the touch device instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns touch device name, or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
