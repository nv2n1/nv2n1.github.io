---
title: "SDL_GetPlatform(3)"
name: "sdl_getplatform"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getplatform/"
description: "SDL_GetPlatform – Get the name of the platform."
---

<p>SDL_GetPlatform – Get the name of the platform.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_platform.h&gt;
const char * SDL_GetPlatform(void);</code></pre><h2>DESCRIPTION</h2>
<p>Here are the names returned for some (but not all) supported platforms:</p>
<p>• &quot;Windows&quot;</p>
<p>• &quot;macOS&quot;</p>
<p>• &quot;Linux&quot;</p>
<p>• &quot;iOS&quot;</p>
<p>• &quot;Android&quot;</p>
 <h2>RETURN VALUE</h2>
<p>Returns the name of the platform. If the correct platform name is not available, returns a string beginning with the text &quot;Unknown&quot;.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
