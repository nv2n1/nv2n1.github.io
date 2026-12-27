---
title: "SDL_GetHapticFeatures(3)"
name: "sdl_gethapticfeatures"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gethapticfeatures/"
description: "SDL_GetHapticFeatures – Get the haptic device's supported features in bitwise manner."
---

<p>SDL_GetHapticFeatures – Get the haptic device's supported features in bitwise manner.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
Uint32 SDL_GetHapticFeatures(SDL_Haptic *haptic);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>the <b>SDL_Haptic</b> device to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a list of supported haptic features in bitwise manner (OR'd), or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HapticEffectSupported</b>(3), <b>SDL_GetMaxHapticEffects</b>(3)</p>
