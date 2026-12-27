---
title: "SDL_HINT_RENDER_DIRECT3D11_WARP(3)"
name: "sdl_hint_render_direct3d11_warp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_render_direct3d11_warp/"
description: "SDL_HINT_RENDER_DIRECT3D11_WARP – A variable controlling whether to use the Direct3D 11 WARP software rasterizer."
---

<p>SDL_HINT_RENDER_DIRECT3D11_WARP – A variable controlling whether to use the Direct3D 11 WARP software rasterizer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_RENDER_DIRECT3D11_WARP "SDL_RENDER_DIRECT3D11_WARP"</code></pre><h2>DESCRIPTION</h2>
<p>For more information, see: https://learn.microsoft.com/en-us/windows/win32/direct3darticles/directx-warp</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Disable WARP rasterizer. (default)</p>
<p>• &quot;1&quot;: Enable WARP rasterizer.</p>
<p>This hint should be set before creating a renderer.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.4.0.</p>
