---
title: "SDL_PlayHapticRumble(3)"
name: "sdl_playhapticrumble"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_playhapticrumble/"
description: "SDL_PlayHapticRumble – Run a simple rumble effect on a haptic device."
---

<p>SDL_PlayHapticRumble – Run a simple rumble effect on a haptic device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
bool SDL_PlayHapticRumble(SDL_Haptic *haptic, float strength, Uint32 length);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>the haptic device to play the rumble effect on.</dd> 
<dt><i>strength</i></dt> 
<dd>strength of the rumble to play as a 0-1 float value.</dd> 
<dt><i>length</i></dt> 
<dd>length of the rumble to play in milliseconds.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_InitHapticRumble</b>(3), <b>SDL_StopHapticRumble</b>(3)</p>
