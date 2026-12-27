---
title: "SDL_GetHaptics(3)"
name: "sdl_gethaptics"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gethaptics/"
description: "SDL_GetHaptics – Get a list of currently connected haptic devices."
---

<p>SDL_GetHaptics – Get a list of currently connected haptic devices.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
SDL_HapticID * SDL_GetHaptics(int *count);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>count</i></dt> 
<dd>a pointer filled in with the number of haptic devices returned, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a 0 terminated array of haptic device instance IDs or NULL on failure; call <b>SDL_GetError</b>() for more information. This should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_OpenHaptic</b>(3)</p>
