---
title: "SDL_AddGamepadMappingsFromFile(3)"
name: "sdl_addgamepadmappingsfromfile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_addgamepadmappingsfromfile/"
description: "SDL_AddGamepadMappingsFromFile – Load a set of gamepad mappings from a file."
---

<p>SDL_AddGamepadMappingsFromFile – Load a set of gamepad mappings from a file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
int SDL_AddGamepadMappingsFromFile(const char *file);</code></pre><h2>DESCRIPTION</h2>
<p>You can call this function several times, if needed, to load different database files.</p>
<p>If a new mapping is loaded for an already known gamepad GUID, the later version will overwrite the one currently loaded.</p>
<p>Any new mappings for already plugged in controllers will generate <b>SDL_EVENT_GAMEPAD_ADDED</b> events.</p>
<p>Mappings not belonging to the current platform or with no platform field specified will be ignored (i.e. mappings for Linux will be ignored in Windows, etc).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>the mappings file to load.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of mappings added or -1 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AddGamepadMapping</b>(3), <b>SDL_AddGamepadMappingsFromIO</b>(3), <b>SDL_GetGamepadMapping</b>(3), <b>SDL_GetGamepadMappingForGUID</b>(3), <b>SDL_HINT_GAMECONTROLLERCONFIG</b>(3), <b>SDL_HINT_GAMECONTROLLERCONFIG_FILE</b>(3), <b>SDL_EVENT_GAMEPAD_ADDED</b>(3)</p>
