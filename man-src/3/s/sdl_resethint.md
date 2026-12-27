---
title: "SDL_ResetHint(3)"
name: "sdl_resethint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_resethint/"
description: "SDL_ResetHint – Reset a hint to the default value."
---

<p>SDL_ResetHint – Reset a hint to the default value.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
bool SDL_ResetHint(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>This will reset a hint to the value of the environment variable, or NULL if the environment isn't set. Callbacks will be called normally with this change.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>the hint to set.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetHint</b>(3), <b>SDL_ResetHints</b>(3)</p>
