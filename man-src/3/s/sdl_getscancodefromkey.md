---
title: "SDL_GetScancodeFromKey(3)"
name: "sdl_getscancodefromkey"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getscancodefromkey/"
description: "SDL_GetScancodeFromKey – Get the scancode corresponding to the given key code according to the current keyboard layout."
---

<p>SDL_GetScancodeFromKey – Get the scancode corresponding to the given key code according to the current keyboard layout.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
SDL_Scancode SDL_GetScancodeFromKey(SDL_Keycode key, SDL_Keymod *modstate);</code></pre><h2>DESCRIPTION</h2>
<p>Note that there may be multiple scancode+modifier states that can generate this keycode, this will just return the first one found.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>key</i></dt> 
<dd>the desired <b>SDL_Keycode</b> to query.</dd> 
<dt><i>modstate</i></dt> 
<dd>a pointer to the modifier state that would be used when the scancode generates this key, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the <b>SDL_Scancode</b> that corresponds to the given <b>SDL_Keycode</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetKeyFromScancode</b>(3), <b>SDL_GetScancodeName</b>(3)</p>
