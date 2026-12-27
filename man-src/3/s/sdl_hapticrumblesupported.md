---
title: "SDL_HapticRumbleSupported(3)"
name: "sdl_hapticrumblesupported"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hapticrumblesupported/"
description: "SDL_HapticRumbleSupported – Check whether rumble is supported on a haptic device."
---

<p>SDL_HapticRumbleSupported – Check whether rumble is supported on a haptic device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
bool SDL_HapticRumbleSupported(SDL_Haptic *haptic);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>haptic device to check for rumble support.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the effect is supported or false if it isn't.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_InitHapticRumble</b>(3)</p>
