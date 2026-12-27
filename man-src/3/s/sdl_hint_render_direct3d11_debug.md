---
title: "SDL_HINT_RENDER_DIRECT3D11_DEBUG(3)"
name: "sdl_hint_render_direct3d11_debug"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_render_direct3d11_debug/"
description: "SDL_HINT_RENDER_DIRECT3D11_DEBUG – A variable controlling whether to enable Direct3D 11+'s Debug Layer."
---

<p>SDL_HINT_RENDER_DIRECT3D11_DEBUG – A variable controlling whether to enable Direct3D 11+'s Debug Layer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_RENDER_DIRECT3D11_DEBUG "SDL_RENDER_DIRECT3D11_DEBUG"</code></pre><h2>DESCRIPTION</h2>
<p>This variable does not have any effect on the Direct3D 9 based renderer.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Disable Debug Layer use. (default)</p>
<p>• &quot;1&quot;: Enable Debug Layer use.</p>
<p>This hint should be set before creating a renderer.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
