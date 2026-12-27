---
title: "SDL_GetGamepadMapping(3)"
name: "sdl_getgamepadmapping"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadmapping/"
description: "SDL_GetGamepadMapping – Get the current mapping of a gamepad."
---

<p>SDL_GetGamepadMapping – Get the current mapping of a gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
char * SDL_GetGamepadMapping(SDL_Gamepad *gamepad);</code></pre><h2>DESCRIPTION</h2>
<p>Details about mappings are discussed with <b>SDL_AddGamepadMapping</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>the gamepad you want to get the current mapping for.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a string that has the gamepad's mapping or NULL if no mapping is available; call <b>SDL_GetError</b>() for more information. This should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AddGamepadMapping</b>(3), <b>SDL_GetGamepadMappingForID</b>(3), <b>SDL_GetGamepadMappingForGUID</b>(3), <b>SDL_SetGamepadMapping</b>(3)</p>
