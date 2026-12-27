---
title: "SDL_GetTouchDevices(3)"
name: "sdl_gettouchdevices"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gettouchdevices/"
description: "SDL_GetTouchDevices – Get a list of registered touch devices."
---

<p>SDL_GetTouchDevices – Get a list of registered touch devices.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_touch.h&gt;
SDL_TouchID * SDL_GetTouchDevices(int *count);</code></pre><h2>DESCRIPTION</h2>
<p>On some platforms SDL first sees the touch device if it was actually used. Therefore the returned list might be empty, although devices are available. After using all devices at least once the number will be correct.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>count</i></dt> 
<dd>a pointer filled in with the number of devices returned, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a 0 terminated array of touch device IDs or NULL on failure; call <b>SDL_GetError</b>() for more information. This should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
