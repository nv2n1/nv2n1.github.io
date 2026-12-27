---
title: "SDL_MAIN_AVAILABLE(3)"
name: "sdl_main_available"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_main_available/"
description: "SDL_MAIN_AVAILABLE – Defined if the target platform offers a special mainline through SDL."
---

<p>SDL_MAIN_AVAILABLE – Defined if the target platform offers a special mainline through SDL.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_main.h&gt;
#define SDL_MAIN_AVAILABLE</code></pre><h2>DESCRIPTION</h2>
<p>This won't be defined otherwise. If defined, SDL's headers will redefine <b>main</b> to <b>SDL_main</b>.</p>
<p>This macro is defined by <b>SDL_main.h</b>, which is not automatically included by <b>SDL.h</b>.</p>
<p>Even if available, an app can define <b>SDL_MAIN_HANDLED</b> and provide their own, if they know what they're doing.</p>
<p>This macro is used internally by SDL, and apps probably shouldn't rely on it.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
