---
title: "SDL_GetHapticID(3)"
name: "sdl_gethapticid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gethapticid/"
description: "SDL_GetHapticID – Get the instance ID of an opened haptic device."
---

<p>SDL_GetHapticID – Get the instance ID of an opened haptic device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
SDL_HapticID SDL_GetHapticID(SDL_Haptic *haptic);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>the <b>SDL_Haptic</b> device to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the instance ID of the specified haptic device on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
