---
title: "SDL_SetHintWithPriority(3)"
name: "sdl_sethintwithpriority"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_sethintwithpriority/"
description: "SDL_SetHintWithPriority – Set a hint with a specific priority."
---

<p>SDL_SetHintWithPriority – Set a hint with a specific priority.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
bool SDL_SetHintWithPriority(const char *name, const char *value, SDL_HintPriority priority);</code></pre><h2>DESCRIPTION</h2>
<p>The priority controls the behavior when setting a hint that already has a value. Hints will replace existing hints of their priority and lower. Environment variables are considered to have override priority.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>the hint to set.</dd> 
<dt><i>value</i></dt> 
<dd>the value of the hint variable.</dd> 
<dt><i>priority</i></dt> 
<dd>the <b>SDL_HintPriority</b> level for the hint.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetHint</b>(3), <b>SDL_ResetHint</b>(3), <b>SDL_SetHint</b>(3)</p>
