---
title: "SDL_CloseHaptic(3)"
name: "sdl_closehaptic"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_closehaptic/"
description: "SDL_CloseHaptic – Close a haptic device previously opened with SDL_OpenHaptic()."
---

<p>SDL_CloseHaptic – Close a haptic device previously opened with <b>SDL_OpenHaptic</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
void SDL_CloseHaptic(SDL_Haptic *haptic);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>the <b>SDL_Haptic</b> device to close.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_OpenHaptic</b>(3)</p>
