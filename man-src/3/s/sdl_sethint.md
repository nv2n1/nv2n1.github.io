---
title: "SDL_SetHint(3)"
name: "sdl_sethint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_sethint/"
description: "SDL_SetHint – Set a hint with normal priority."
---

<p>SDL_SetHint – Set a hint with normal priority.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
bool SDL_SetHint(const char *name, const char *value);</code></pre><h2>DESCRIPTION</h2>
<p>Hints will not be set if there is an existing override hint or environment variable that takes precedence. You can use <b>SDL_SetHintWithPriority</b>() to set the hint with override priority instead.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>the hint to set.</dd> 
<dt><i>value</i></dt> 
<dd>the value of the hint variable.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetHint</b>(3), <b>SDL_ResetHint</b>(3), <b>SDL_SetHintWithPriority</b>(3)</p>
