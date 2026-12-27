---
title: "SDL_StopHapticRumble(3)"
name: "sdl_stophapticrumble"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_stophapticrumble/"
description: "SDL_StopHapticRumble – Stop the simple rumble on a haptic device."
---

<p>SDL_StopHapticRumble – Stop the simple rumble on a haptic device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
bool SDL_StopHapticRumble(SDL_Haptic *haptic);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>the haptic device to stop the rumble effect on.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_PlayHapticRumble</b>(3)</p>
