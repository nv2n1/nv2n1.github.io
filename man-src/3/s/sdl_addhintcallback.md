---
title: "SDL_AddHintCallback(3)"
name: "sdl_addhintcallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_addhintcallback/"
description: "SDL_AddHintCallback – Add a function to watch a particular hint."
---

<p>SDL_AddHintCallback – Add a function to watch a particular hint.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
bool SDL_AddHintCallback(const char *name, SDL_HintCallback callback, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>The callback function is called _during_ this function, to provide it an initial value, and again each time the hint's value changes.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>the hint to watch.</dd> 
<dt><i>callback</i></dt> 
<dd>An <b>SDL_HintCallback</b> function that will be called when the hint value changes.</dd> 
<dt><i>userdata</i></dt> 
<dd>a pointer to pass to the callback function.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RemoveHintCallback</b>(3)</p>
