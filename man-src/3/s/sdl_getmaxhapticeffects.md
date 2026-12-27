---
title: "SDL_GetMaxHapticEffects(3)"
name: "sdl_getmaxhapticeffects"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getmaxhapticeffects/"
description: "SDL_GetMaxHapticEffects – Get the number of effects a haptic device can store."
---

<p>SDL_GetMaxHapticEffects – Get the number of effects a haptic device can store.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
int SDL_GetMaxHapticEffects(SDL_Haptic *haptic);</code></pre><h2>DESCRIPTION</h2>
<p>On some platforms this isn't fully supported, and therefore is an approximation. Always check to see if your created effect was actually created and do not rely solely on <b>SDL_GetMaxHapticEffects</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>the <b>SDL_Haptic</b> device to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of effects the haptic device can store or a negative error code on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetMaxHapticEffectsPlaying</b>(3), <b>SDL_GetHapticFeatures</b>(3)</p>
