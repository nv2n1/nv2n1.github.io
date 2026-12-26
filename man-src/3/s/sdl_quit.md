---
title: "sdl_quit(3)"
name: "sdl_quit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_quit/"
description: "SDL_Quit – Clean up all initialized subsystems."
---

<p>SDL_Quit – Clean up all initialized subsystems.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_init.h&gt;
void SDL_Quit(void);</code></pre><h2>DESCRIPTION</h2>
<p>You should call this function even if you have already shutdown each initialized subsystem with <b>SDL_QuitSubSystem</b>(). It is safe to call this function even in the case of errors in initialization.</p>
<p>You can use this function with atexit() to ensure that it is run when your application is shutdown, but it is not wise to do this from a library or other dynamically loaded code.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_init/">SDL_Init</a></b>(3), <b><a href="/docs/linux/man/3-sdl_quitsubsystem/">SDL_QuitSubSystem</a></b>(3)</p>
