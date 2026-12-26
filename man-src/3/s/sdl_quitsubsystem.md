---
title: "sdl_quitsubsystem(3)"
name: "sdl_quitsubsystem"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_quitsubsystem/"
description: "SDL_QuitSubSystem – Shut down specific SDL subsystems."
---

<p>SDL_QuitSubSystem – Shut down specific SDL subsystems.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_init.h&gt;
void SDL_QuitSubSystem(SDL_InitFlags flags);</code></pre><h2>DESCRIPTION</h2>
<p>You still need to call <b>SDL_Quit</b>() even if you close all open subsystems with <b>SDL_QuitSubSystem</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>flags</i></dt> 
<dd>any of the flags used by <b>SDL_Init</b>(); see <b>SDL_Init</b> for details.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_initsubsystem/">SDL_InitSubSystem</a></b>(3), <b><a href="/docs/linux/man/3-sdl_quit/">SDL_Quit</a></b>(3)</p>
