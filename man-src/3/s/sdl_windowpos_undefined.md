---
title: "SDL_WINDOWPOS_UNDEFINED(3)"
name: "sdl_windowpos_undefined"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_windowpos_undefined/"
description: "SDL_WINDOWPOS_UNDEFINED – Used to indicate that you don't care what the window position/display is."
---

<p>SDL_WINDOWPOS_UNDEFINED – Used to indicate that you don't care what the window position/display is.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
#define SDL_WINDOWPOS_UNDEFINED         SDL_WINDOWPOS_UNDEFINED_DISPLAY(0)</code></pre><h2>DESCRIPTION</h2>
<p>This always uses the primary display.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetWindowPosition</b>(3)</p>
