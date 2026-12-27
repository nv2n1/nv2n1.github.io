---
title: "SDL_GetVersion(3)"
name: "sdl_getversion"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getversion/"
description: "SDL_GetVersion – Get the version of SDL that is linked against your program."
---

<p>SDL_GetVersion – Get the version of SDL that is linked against your program.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_version.h&gt;
int SDL_GetVersion(void);</code></pre><h2>DESCRIPTION</h2>
<p>If you are linking to SDL dynamically, then it is possible that the current version will be different than the version you compiled against. This function returns the current version, while <b>SDL_VERSION</b> is the version you compiled with.</p>
<p>This function may be called safely at any time, even before <b>SDL_Init</b>().</p>
 <h2>RETURN VALUE</h2>
<p>Returns the version of the linked library.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetRevision</b>(3)</p>
