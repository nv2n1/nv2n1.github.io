---
title: "SDL_GetHapticNameForID(3)"
name: "sdl_gethapticnameforid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gethapticnameforid/"
description: "SDL_GetHapticNameForID – Get the implementation dependent name of a haptic device."
---

<p>SDL_GetHapticNameForID – Get the implementation dependent name of a haptic device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
const char * SDL_GetHapticNameForID(SDL_HapticID instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>This can be called before any haptic devices are opened.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the haptic device instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the name of the selected haptic device. If no name can be found, this function returns NULL; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetHapticName</b>(3), <b>SDL_OpenHaptic</b>(3)</p>
