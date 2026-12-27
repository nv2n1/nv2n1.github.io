---
title: "SDL_SetMainReady(3)"
name: "sdl_setmainready"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setmainready/"
description: "SDL_SetMainReady – Circumvent failure of SDL_Init() when not using SDL_main() as an entry point."
---

<p>SDL_SetMainReady – Circumvent failure of <b>SDL_Init</b>() when not using <b>SDL_main</b>() as an entry point.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_main.h&gt;
void SDL_SetMainReady(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function is defined in <b>SDL_main</b>.h, along with the preprocessor rule to redefine main() as <b>SDL_main</b>(). Thus to ensure that your main() function will not be changed it is necessary to define <b>SDL_MAIN_HANDLED</b> before including SDL.h.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_init/">SDL_Init</a></b>(3)</p>
