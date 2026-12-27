---
title: "SDL_SetScancodeName(3)"
name: "sdl_setscancodename"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setscancodename/"
description: "SDL_SetScancodeName – Set a human-readable name for a scancode."
---

<p>SDL_SetScancodeName – Set a human-readable name for a scancode.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
bool SDL_SetScancodeName(SDL_Scancode scancode, const char *name);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>scancode</i></dt> 
<dd>the desired <b>SDL_Scancode</b>.  </dd> 
<dt><i>name</i></dt> 
<dd>the name to use for the scancode, encoded as UTF-8. The string is not copied, so the pointer given to this function must stay valid while SDL is being used.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetScancodeName</b>(3)</p>
