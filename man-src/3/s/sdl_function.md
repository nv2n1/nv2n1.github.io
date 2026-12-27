---
title: "SDL_FUNCTION(3)"
name: "sdl_function"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_function/"
description: "SDL_FUNCTION – A constant that contains the current function being compiled."
---

<p>SDL_FUNCTION – A constant that contains the current function being compiled.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
#define SDL_FUNCTION __FUNCTION__</code></pre><h2>DESCRIPTION</h2>
<p>If SDL can't figure how the compiler reports this, it will use &quot;???&quot;.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
