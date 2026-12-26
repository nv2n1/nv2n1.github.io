---
title: "sdl_wasinit(3)"
name: "sdl_wasinit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_wasinit/"
description: "SDL_WasInit – Get a mask of the specified subsystems which are currently initialized."
---

<p>SDL_WasInit – Get a mask of the specified subsystems which are currently initialized.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_init.h&gt;
SDL_InitFlags SDL_WasInit(SDL_InitFlags flags);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>flags</i></dt> 
<dd>any of the flags used by <b>SDL_Init</b>(); see <b>SDL_Init</b> for details.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a mask of all initialized subsystems if <b>flags</b> is 0, otherwise it returns the initialization status of the specified subsystems.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_init/">SDL_Init</a></b>(3), <b><a href="/docs/linux/man/3-sdl_initsubsystem/">SDL_InitSubSystem</a></b>(3)</p>
