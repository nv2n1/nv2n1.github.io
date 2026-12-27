---
title: "SDL_SetHapticGain(3)"
name: "sdl_sethapticgain"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_sethapticgain/"
description: "SDL_SetHapticGain – Set the global gain of the specified haptic device."
---

<p>SDL_SetHapticGain – Set the global gain of the specified haptic device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
bool SDL_SetHapticGain(SDL_Haptic *haptic, int gain);</code></pre><h2>DESCRIPTION</h2>
<p>Device must support the <b>SDL_HAPTIC_GAIN</b> feature.</p>
<p>The user may specify the maximum gain by setting the environment variable <b>SDL_HAPTIC_GAIN_MAX</b> which should be between 0 and 100. All calls to <b>SDL_SetHapticGain</b>() will scale linearly using <b>SDL_HAPTIC_GAIN_MAX</b> as the maximum.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>the <b>SDL_Haptic</b> device to set the gain on.</dd> 
<dt><i>gain</i></dt> 
<dd>value to set the gain to, should be between 0 and 100 (0 - 100).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetHapticFeatures</b>(3)</p>
