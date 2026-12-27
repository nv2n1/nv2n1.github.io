---
title: "SDL_PLATFORM_WINDOWS(3)"
name: "sdl_platform_windows"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_platform_windows/"
description: "SDL_PLATFORM_WINDOWS – A preprocessor macro that is only defined if compiling for Windows."
---

<p>SDL_PLATFORM_WINDOWS – A preprocessor macro that is only defined if compiling for Windows.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_platform_defines.h&gt;
#define SDL_PLATFORM_WINDOWS 1</code></pre><h2>DESCRIPTION</h2>
<p>This also covers several other platforms, like Microsoft GDK, Xbox, WinRT, etc. Each will have their own more-specific platform macros, too.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_PLATFORM_WIN32</b>(3), <b>SDL_PLATFORM_XBOXONE</b>(3), <b>SDL_PLATFORM_XBOXSERIES</b>(3), <b>SDL_PLATFORM_WINGDK</b>(3), <b>SDL_PLATFORM_GDK</b>(3)</p>
