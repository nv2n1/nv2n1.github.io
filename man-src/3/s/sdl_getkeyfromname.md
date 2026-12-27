---
title: "SDL_GetKeyFromName(3)"
name: "sdl_getkeyfromname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getkeyfromname/"
description: "SDL_GetKeyFromName – Get a key code from a human-readable name."
---

<p>SDL_GetKeyFromName – Get a key code from a human-readable name.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
SDL_Keycode SDL_GetKeyFromName(const char *name);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>the human-readable key name.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns key code, or <b>SDLK_UNKNOWN</b> if the name wasn't recognized; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetKeyFromScancode</b>(3), <b><a href="/docs/linux/man/3-sdl_getkeyname/">SDL_GetKeyName</a></b>(3), <b>SDL_GetScancodeFromName</b>(3)</p>
