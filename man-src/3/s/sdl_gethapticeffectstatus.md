---
title: "SDL_GetHapticEffectStatus(3)"
name: "sdl_gethapticeffectstatus"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gethapticeffectstatus/"
description: "SDL_GetHapticEffectStatus – Get the status of the current effect on the specified haptic device."
---

<p>SDL_GetHapticEffectStatus – Get the status of the current effect on the specified haptic device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
bool SDL_GetHapticEffectStatus(SDL_Haptic *haptic, SDL_HapticEffectID effect);</code></pre><h2>DESCRIPTION</h2>
<p>Device must support the <b>SDL_HAPTIC_STATUS</b> feature.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>the <b>SDL_Haptic</b> device to query for the effect status on.</dd> 
<dt><i>effect</i></dt> 
<dd>the ID of the haptic effect to query its status.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if it is playing, false if it isn't playing or haptic status isn't supported.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetHapticFeatures</b>(3)</p>
