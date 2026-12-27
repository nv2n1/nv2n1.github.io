---
title: "SDL_WINDOWPOS_CENTERED_MASK(3)"
name: "sdl_windowpos_centered_mask"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_windowpos_centered_mask/"
description: "SDL_WINDOWPOS_CENTERED_MASK – A magic value used with SDL_WINDOWPOS_CENTERED."
---

<p>SDL_WINDOWPOS_CENTERED_MASK – A magic value used with <b>SDL_WINDOWPOS_CENTERED</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
#define SDL_WINDOWPOS_CENTERED_MASK    0x2FFF0000u</code></pre><h2>DESCRIPTION</h2>
<p>Generally this macro isn't used directly, but rather through <b>SDL_WINDOWPOS_CENTERED</b> or <b>SDL_WINDOWPOS_CENTERED_DISPLAY</b>.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetWindowPosition</b>(3)</p>
