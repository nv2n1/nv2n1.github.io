---
title: "SDL_GetNumHapticAxes(3)"
name: "sdl_getnumhapticaxes"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getnumhapticaxes/"
description: "SDL_GetNumHapticAxes – Get the number of haptic axes the device has."
---

<p>SDL_GetNumHapticAxes – Get the number of haptic axes the device has.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
int SDL_GetNumHapticAxes(SDL_Haptic *haptic);</code></pre><h2>DESCRIPTION</h2>
<p>The number of haptic axes might be useful if working with the <b>SDL_HapticDirection</b> effect.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>the <b>SDL_Haptic</b> device to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of axes on success or -1 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
