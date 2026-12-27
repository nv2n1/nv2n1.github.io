---
title: "SDL_SetHapticAutocenter(3)"
name: "sdl_sethapticautocenter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_sethapticautocenter/"
description: "SDL_SetHapticAutocenter – Set the global autocenter of the device."
---

<p>SDL_SetHapticAutocenter – Set the global autocenter of the device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
bool SDL_SetHapticAutocenter(SDL_Haptic *haptic, int autocenter);</code></pre><h2>DESCRIPTION</h2>
<p>Autocenter should be between 0 and 100. Setting it to 0 will disable autocentering.</p>
<p>Device must support the <b>SDL_HAPTIC_AUTOCENTER</b> feature.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>the <b>SDL_Haptic</b> device to set autocentering on.</dd> 
<dt><i>autocenter</i></dt> 
<dd>value to set autocenter to (0-100).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetHapticFeatures</b>(3)</p>
