---
title: "SDL_VERSION(3)"
name: "sdl_version"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_version/"
description: "SDL_VERSION – This is the version number macro for the current SDL version."
---

<p>SDL_VERSION – This is the version number macro for the current SDL version.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_version.h&gt;
#define SDL_VERSION \
    SDL_VERSIONNUM(SDL_MAJOR_VERSION, SDL_MINOR_VERSION, SDL_MICRO_VERSION)</code></pre><h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetVersion</b>(3)</p>
