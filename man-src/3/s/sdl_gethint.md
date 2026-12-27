---
title: "SDL_GetHint(3)"
name: "sdl_gethint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gethint/"
description: "SDL_GetHint – Get the value of a hint."
---

<p>SDL_GetHint – Get the value of a hint.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
const char* SDL_GetHint(const char *name);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>the hint to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the string value of a hint or NULL if the hint isn't set.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetHint</b>(3), <b>SDL_SetHintWithPriority</b>(3)</p>
