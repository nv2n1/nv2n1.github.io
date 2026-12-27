---
title: "SDL_GetScancodeFromName(3)"
name: "sdl_getscancodefromname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getscancodefromname/"
description: "SDL_GetScancodeFromName – Get a scancode from a human-readable name."
---

<p>SDL_GetScancodeFromName – Get a scancode from a human-readable name.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
SDL_Scancode SDL_GetScancodeFromName(const char *name);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>the human-readable scancode name.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the <b>SDL_Scancode</b>, or <b>SDL_SCANCODE_UNKNOWN</b> if the name wasn't recognized; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetKeyFromName</b>(3), <b>SDL_GetScancodeFromKey</b>(3), <b>SDL_GetScancodeName</b>(3)</p>
