---
title: "SDL_MAIN_USE_CALLBACKS(3)"
name: "sdl_main_use_callbacks"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_main_use_callbacks/"
description: "SDL_MAIN_USE_CALLBACKS – Inform SDL to use the main callbacks instead of main."
---

<p>SDL_MAIN_USE_CALLBACKS – Inform SDL to use the main callbacks instead of main.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_main.h&gt;
#define SDL_MAIN_USE_CALLBACKS 1</code></pre><h2>DESCRIPTION</h2>
<p>SDL does not define this macro, but will check if it is defined when including <b>SDL_main.h</b>. If defined, SDL will expect the app to provide several functions: <b>SDL_AppInit</b>, <b>SDL_AppEvent</b>, <b>SDL_AppIterate</b>, and <b>SDL_AppQuit</b>. The app should not provide a <b>main</b> function in this case, and doing so will likely cause the build to fail.</p>
<p>Please see [README-main-functions](README-main-functions), (or docs/README-main-functions.md in the source tree) for a more detailed explanation.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is used by the headers since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AppInit</b>(3), <b>SDL_AppEvent</b>(3), <b>SDL_AppIterate</b>(3), <b>SDL_AppQuit</b>(3)</p>
