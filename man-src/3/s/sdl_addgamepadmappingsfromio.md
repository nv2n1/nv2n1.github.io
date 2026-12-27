---
title: "SDL_AddGamepadMappingsFromIO(3)"
name: "sdl_addgamepadmappingsfromio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_addgamepadmappingsfromio/"
description: "SDL_AddGamepadMappingsFromIO – Load a set of gamepad mappings from an SDL_IOStream."
---

<p>SDL_AddGamepadMappingsFromIO – Load a set of gamepad mappings from an <b>SDL_IOStream</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
int SDL_AddGamepadMappingsFromIO(SDL_IOStream *src, bool closeio);</code></pre><h2>DESCRIPTION</h2>
<p>You can call this function several times, if needed, to load different database files.</p>
<p>If a new mapping is loaded for an already known gamepad GUID, the later version will overwrite the one currently loaded.</p>
<p>Any new mappings for already plugged in controllers will generate <b>SDL_EVENT_GAMEPAD_ADDED</b> events.</p>
<p>Mappings not belonging to the current platform or with no platform field specified will be ignored (i.e. mappings for Linux will be ignored in Windows, etc).</p>
<p>This function will load the text database entirely in memory before processing it, so take this into consideration if you are in a memory constrained environment.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>the data stream for the mappings to be added.</dd> 
<dt><i>closeio</i></dt> 
<dd>if true, calls <b>SDL_CloseIO</b>() on <b>src</b> before returning, even in the case of an error.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of mappings added or -1 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AddGamepadMapping</b>(3), <b>SDL_AddGamepadMappingsFromFile</b>(3), <b>SDL_GetGamepadMapping</b>(3), <b>SDL_GetGamepadMappingForGUID</b>(3), <b>SDL_HINT_GAMECONTROLLERCONFIG</b>(3), <b>SDL_HINT_GAMECONTROLLERCONFIG_FILE</b>(3), <b>SDL_EVENT_GAMEPAD_ADDED</b>(3)</p>
