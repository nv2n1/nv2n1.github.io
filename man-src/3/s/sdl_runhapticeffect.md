---
title: "SDL_RunHapticEffect(3)"
name: "sdl_runhapticeffect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_runhapticeffect/"
description: "SDL_RunHapticEffect – Run the haptic effect on its associated haptic device."
---

<p>SDL_RunHapticEffect – Run the haptic effect on its associated haptic device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
bool SDL_RunHapticEffect(SDL_Haptic *haptic, SDL_HapticEffectID effect, Uint32 iterations);</code></pre><h2>DESCRIPTION</h2>
<p>To repeat the effect over and over indefinitely, set <b>iterations</b> to <b>SDL_HAPTIC_INFINITY</b>. (Repeats the envelope - attack and fade.) To make one instance of the effect last indefinitely (so the effect does not fade), set the effect's <b>length</b> in its structure/union to <b>SDL_HAPTIC_INFINITY</b> instead.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>the <b>SDL_Haptic</b> device to run the effect on.</dd> 
<dt><i>effect</i></dt> 
<dd>the ID of the haptic effect to run.</dd> 
<dt><i>iterations</i></dt> 
<dd>the number of iterations to run the effect; use <b>SDL_HAPTIC_INFINITY</b> to repeat forever.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetHapticEffectStatus</b>(3), <b>SDL_StopHapticEffect</b>(3), <b>SDL_StopHapticEffects</b>(3)</p>
