---
title: "SDL_MAIN_HANDLED(3)"
name: "sdl_main_handled"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_main_handled/"
description: "SDL_MAIN_HANDLED – Inform SDL that the app is providing an entry point instead of SDL."
---

<p>SDL_MAIN_HANDLED – Inform SDL that the app is providing an entry point instead of SDL.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_main.h&gt;
#define SDL_MAIN_HANDLED 1</code></pre><h2>DESCRIPTION</h2>
<p>SDL does not define this macro, but will check if it is defined when including <b>SDL_main.h</b>. If defined, SDL will expect the app to provide the proper entry point for the platform, and all the other magic details needed, like manually calling <b>SDL_SetMainReady</b>.</p>
<p>Please see [README-main-functions](README-main-functions), (or docs/README-main-functions.md in the source tree) for a more detailed explanation.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is used by the headers since SDL 3.2.0.</p>
