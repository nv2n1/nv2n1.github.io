---
title: "SDL_HINT_RENDER_DIRECT3D_THREADSAFE(3)"
name: "sdl_hint_render_direct3d_threadsafe"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_render_direct3d_threadsafe/"
description: "SDL_HINT_RENDER_DIRECT3D_THREADSAFE – A variable controlling whether the Direct3D device is initialized for thread-safe operations."
---

<p>SDL_HINT_RENDER_DIRECT3D_THREADSAFE – A variable controlling whether the Direct3D device is initialized for thread-safe operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_RENDER_DIRECT3D_THREADSAFE "SDL_RENDER_DIRECT3D_THREADSAFE"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Thread-safety is not enabled. (default)</p>
<p>• &quot;1&quot;: Thread-safety is enabled.</p>
<p>This hint should be set before creating a renderer.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
