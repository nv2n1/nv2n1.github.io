---
title: "SDL_PLATFORM_WIN32(3)"
name: "sdl_platform_win32"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_platform_win32/"
description: "SDL_PLATFORM_WIN32 – A preprocessor macro that is only defined if compiling for desktop Windows."
---

<p>SDL_PLATFORM_WIN32 – A preprocessor macro that is only defined if compiling for desktop Windows.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_platform_defines.h&gt;
#define SDL_PLATFORM_WIN32 1</code></pre><h2>DESCRIPTION</h2>
<p>Despite the &quot;32&quot;, this also covers 64-bit Windows; as an informal convention, its system layer tends to still be referred to as &quot;the Win32 API.&quot;</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
