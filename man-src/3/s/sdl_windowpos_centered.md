---
title: "SDL_WINDOWPOS_CENTERED(3)"
name: "sdl_windowpos_centered"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_windowpos_centered/"
description: "SDL_WINDOWPOS_CENTERED – Used to indicate that the window position should be centered."
---

<p>SDL_WINDOWPOS_CENTERED – Used to indicate that the window position should be centered.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
#define SDL_WINDOWPOS_CENTERED         SDL_WINDOWPOS_CENTERED_DISPLAY(0)</code></pre><h2>DESCRIPTION</h2>
<p>This always uses the primary display.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetWindowPosition</b>(3)</p>
