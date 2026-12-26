---
title: "sdl_initsubsystem(3)"
name: "sdl_initsubsystem"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_initsubsystem/"
description: "SDL_InitSubSystem – Compatibility function to initialize the SDL library."
---

<p>SDL_InitSubSystem – Compatibility function to initialize the SDL library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_init.h&gt;
bool SDL_InitSubSystem(SDL_InitFlags flags);</code></pre><h2>DESCRIPTION</h2>
<p>This function and <b>SDL_Init</b>() are interchangeable.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>flags</i></dt> 
<dd>any of the flags used by <b>SDL_Init</b>(); see <b>SDL_Init</b> for details.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_init/">SDL_Init</a></b>(3), <b><a href="/docs/linux/man/3-sdl_quit/">SDL_Quit</a></b>(3), <b><a href="/docs/linux/man/3-sdl_quitsubsystem/">SDL_QuitSubSystem</a></b>(3)</p>
