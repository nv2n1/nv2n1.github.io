---
title: "SDL_ResumeHaptic(3)"
name: "sdl_resumehaptic"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_resumehaptic/"
description: "SDL_ResumeHaptic – Resume a haptic device."
---

<p>SDL_ResumeHaptic – Resume a haptic device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
bool SDL_ResumeHaptic(SDL_Haptic *haptic);</code></pre><h2>DESCRIPTION</h2>
<p>Call to unpause after <b>SDL_PauseHaptic</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haptic</i></dt> 
<dd>the <b>SDL_Haptic</b> device to unpause.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_PauseHaptic</b>(3)</p>
