---
title: "SDL_GetMaxHapticEffectsPlaying(3)"
name: "sdl_getmaxhapticeffectsplaying"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getmaxhapticeffectsplaying/"
description: "SDL_GetMaxHapticEffectsPlaying – Get the number of effects a haptic device can play at the same time."
---

<p>SDL_GetMaxHapticEffectsPlaying – Get the number of effects a haptic device can play at the same time.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
int SDL_GetMaxHapticEffectsPlaying(SDL_Haptic *haptic);</code></pre><h2>DESCRIPTION</h2>
<p>This is not supported on all platforms, but will always return a value.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>the <b>SDL_Haptic</b> device to query maximum playing effects.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of effects the haptic device can play at the same time or -1 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetMaxHapticEffects</b>(3), <b>SDL_GetHapticFeatures</b>(3)</p>
