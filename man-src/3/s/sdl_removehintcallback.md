---
title: "SDL_RemoveHintCallback(3)"
name: "sdl_removehintcallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_removehintcallback/"
description: "SDL_RemoveHintCallback – Remove a function watching a particular hint."
---

<p>SDL_RemoveHintCallback – Remove a function watching a particular hint.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
void SDL_RemoveHintCallback(const char *name,
                            SDL_HintCallback callback,
                            void *userdata);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>the hint being watched.</dd> 
<dt><i>callback</i></dt> 
<dd>an <b>SDL_HintCallback</b> function that will be called when the hint value changes.</dd> 
<dt><i>userdata</i></dt> 
<dd>a pointer being passed to the callback function.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AddHintCallback</b>(3)</p>
