---
title: "SDL_GetHintBoolean(3)"
name: "sdl_gethintboolean"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gethintboolean/"
description: "SDL_GetHintBoolean – Get the boolean value of a hint variable."
---

<p>SDL_GetHintBoolean – Get the boolean value of a hint variable.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
bool SDL_GetHintBoolean(const char *name, bool default_value);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>the name of the hint to get the boolean value from.</dd> 
<dt><i>default_value</i></dt> 
<dd>the value to return if the hint does not exist.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the boolean value of a hint or the provided default value if the hint does not exist.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetHint</b>(3), <b>SDL_SetHint</b>(3)</p>
