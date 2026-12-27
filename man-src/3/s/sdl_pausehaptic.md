---
title: "SDL_PauseHaptic(3)"
name: "sdl_pausehaptic"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_pausehaptic/"
description: "SDL_PauseHaptic – Pause a haptic device."
---

<p>SDL_PauseHaptic – Pause a haptic device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
bool SDL_PauseHaptic(SDL_Haptic *haptic);</code></pre><h2>DESCRIPTION</h2>
<p>Device must support the <b>SDL_HAPTIC_PAUSE</b> feature. Call <b>SDL_ResumeHaptic</b>() to resume playback.</p>
<p>Do not modify the effects nor add new ones while the device is paused. That can cause all sorts of weird errors.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>the <b>SDL_Haptic</b> device to pause.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ResumeHaptic</b>(3)</p>
