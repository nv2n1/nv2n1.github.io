---
title: "SDL_GetHapticFromID(3)"
name: "sdl_gethapticfromid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gethapticfromid/"
description: "SDL_GetHapticFromID – Get the SDL_Haptic associated with an instance ID, if it has been opened."
---

<p>SDL_GetHapticFromID – Get the <b>SDL_Haptic</b> associated with an instance ID, if it has been opened.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
SDL_Haptic * SDL_GetHapticFromID(SDL_HapticID instance_id);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the instance ID to get the <b>SDL_Haptic</b> for.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an <b>SDL_Haptic</b> on success or NULL on failure or if it hasn't been opened yet; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
