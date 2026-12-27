---
title: "SDL_GetHapticName(3)"
name: "sdl_gethapticname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gethapticname/"
description: "SDL_GetHapticName – Get the implementation dependent name of a haptic device."
---

<p>SDL_GetHapticName – Get the implementation dependent name of a haptic device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
const char * SDL_GetHapticName(SDL_Haptic *haptic);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>the <b>SDL_Haptic</b> obtained from <b>SDL_OpenJoystick</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the name of the selected haptic device. If no name can be found, this function returns NULL; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetHapticNameForID</b>(3)</p>
