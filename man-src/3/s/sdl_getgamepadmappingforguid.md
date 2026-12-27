---
title: "SDL_GetGamepadMappingForGUID(3)"
name: "sdl_getgamepadmappingforguid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadmappingforguid/"
description: "SDL_GetGamepadMappingForGUID – Get the gamepad mapping string for a given GUID."
---

<p>SDL_GetGamepadMappingForGUID – Get the gamepad mapping string for a given GUID.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
char * SDL_GetGamepadMappingForGUID(SDL_GUID guid);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>guid</i></dt> 
<dd>a structure containing the GUID for which a mapping is desired.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a mapping string or NULL on failure; call <b>SDL_GetError</b>() for more information. This should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetJoystickGUIDForID</b>(3), <b>SDL_GetJoystickGUID</b>(3)</p>
