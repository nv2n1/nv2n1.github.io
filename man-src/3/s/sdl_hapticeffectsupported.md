---
title: "SDL_HapticEffectSupported(3)"
name: "sdl_hapticeffectsupported"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hapticeffectsupported/"
description: "SDL_HapticEffectSupported – Check to see if an effect is supported by a haptic device."
---

<p>SDL_HapticEffectSupported – Check to see if an effect is supported by a haptic device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
bool SDL_HapticEffectSupported(SDL_Haptic *haptic, const SDL_HapticEffect *effect);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>the <b>SDL_Haptic</b> device to query.</dd> 
<dt><i>effect</i></dt> 
<dd>the desired effect to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the effect is supported or false if it isn't.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateHapticEffect</b>(3), <b>SDL_GetHapticFeatures</b>(3)</p>
