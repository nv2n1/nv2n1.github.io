---
title: "SDL_PLATFORM_LINUX(3)"
name: "sdl_platform_linux"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_platform_linux/"
description: "SDL_PLATFORM_LINUX – A preprocessor macro that is only defined if compiling for Linux."
---

<p>SDL_PLATFORM_LINUX – A preprocessor macro that is only defined if compiling for Linux.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_platform_defines.h&gt;
#define SDL_PLATFORM_LINUX 1</code></pre><h2>DESCRIPTION</h2>
<p>Note that Android, although ostensibly a Linux-based system, will not define this. It defines <b>SDL_PLATFORM_ANDROID</b> instead.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
