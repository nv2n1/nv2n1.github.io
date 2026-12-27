---
title: "SDL_UpdateHapticEffect(3)"
name: "sdl_updatehapticeffect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_updatehapticeffect/"
description: "SDL_UpdateHapticEffect – Update the properties of an effect."
---

<p>SDL_UpdateHapticEffect – Update the properties of an effect.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
bool SDL_UpdateHapticEffect(SDL_Haptic *haptic, SDL_HapticEffectID effect, const SDL_HapticEffect *data);</code></pre><h2>DESCRIPTION</h2>
<p>Can be used dynamically, although behavior when dynamically changing direction may be strange. Specifically the effect may re-upload itself and start playing from the start. You also cannot change the type either when running <b>SDL_UpdateHapticEffect</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>the <b>SDL_Haptic</b> device that has the effect.</dd> 
<dt><i>effect</i></dt> 
<dd>the identifier of the effect to update.</dd> 
<dt><i>data</i></dt> 
<dd>an <b>SDL_HapticEffect</b> structure containing the new effect properties to use.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateHapticEffect</b>(3), <b>SDL_RunHapticEffect</b>(3)</p>
