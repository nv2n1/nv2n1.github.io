---
title: "SDL_CreateHapticEffect(3)"
name: "sdl_createhapticeffect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createhapticeffect/"
description: "SDL_CreateHapticEffect – Create a new haptic effect on a specified device."
---

<p>SDL_CreateHapticEffect – Create a new haptic effect on a specified device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
SDL_HapticEffectID SDL_CreateHapticEffect(SDL_Haptic *haptic, const SDL_HapticEffect *effect);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>an <b>SDL_Haptic</b> device to create the effect on.</dd> 
<dt><i>effect</i></dt> 
<dd>an <b>SDL_HapticEffect</b> structure containing the properties of the effect to create.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the ID of the effect on success or -1 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DestroyHapticEffect</b>(3), <b>SDL_RunHapticEffect</b>(3), <b>SDL_UpdateHapticEffect</b>(3)</p>
