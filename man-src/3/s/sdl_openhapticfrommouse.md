---
title: "SDL_OpenHapticFromMouse(3)"
name: "sdl_openhapticfrommouse"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_openhapticfrommouse/"
description: "SDL_OpenHapticFromMouse – Try to open a haptic device from the current mouse."
---

<p>SDL_OpenHapticFromMouse – Try to open a haptic device from the current mouse.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
SDL_Haptic * SDL_OpenHapticFromMouse(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns the haptic device identifier or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CloseHaptic</b>(3), <b>SDL_IsMouseHaptic</b>(3)</p>
