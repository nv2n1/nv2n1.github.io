---
title: "SDL_DestroyHapticEffect(3)"
name: "sdl_destroyhapticeffect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_destroyhapticeffect/"
description: "SDL_DestroyHapticEffect – Destroy a haptic effect on the device."
---

<p>SDL_DestroyHapticEffect – Destroy a haptic effect on the device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
void SDL_DestroyHapticEffect(SDL_Haptic *haptic, SDL_HapticEffectID effect);</code></pre><h2>DESCRIPTION</h2>
<p>This will stop the effect if it's running. Effects are automatically destroyed when the device is closed.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>the <b>SDL_Haptic</b> device to destroy the effect on.</dd> 
<dt><i>effect</i></dt> 
<dd>the ID of the haptic effect to destroy.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateHapticEffect</b>(3)</p>
