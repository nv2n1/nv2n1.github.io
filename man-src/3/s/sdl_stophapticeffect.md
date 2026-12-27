---
title: "SDL_StopHapticEffect(3)"
name: "sdl_stophapticeffect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_stophapticeffect/"
description: "SDL_StopHapticEffect – Stop the haptic effect on its associated haptic device."
---

<p>SDL_StopHapticEffect – Stop the haptic effect on its associated haptic device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
bool SDL_StopHapticEffect(SDL_Haptic *haptic, SDL_HapticEffectID effect);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>the <b>SDL_Haptic</b> device to stop the effect on.</dd> 
<dt><i>effect</i></dt> 
<dd>the ID of the haptic effect to stop.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RunHapticEffect</b>(3), <b>SDL_StopHapticEffects</b>(3)</p>
