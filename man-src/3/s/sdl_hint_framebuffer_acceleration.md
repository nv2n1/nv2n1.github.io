---
title: "SDL_HINT_FRAMEBUFFER_ACCELERATION(3)"
name: "sdl_hint_framebuffer_acceleration"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_framebuffer_acceleration/"
description: "SDL_HINT_FRAMEBUFFER_ACCELERATION – A variable controlling how 3D acceleration is used to accelerate the SDL screen surface."
---

<p>SDL_HINT_FRAMEBUFFER_ACCELERATION – A variable controlling how 3D acceleration is used to accelerate the SDL screen surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_FRAMEBUFFER_ACCELERATION "SDL_FRAMEBUFFER_ACCELERATION"</code></pre><h2>DESCRIPTION</h2>
<p>SDL can try to accelerate the SDL screen surface by using streaming textures with a 3D rendering engine. This variable controls whether and how this is done.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Disable 3D acceleration</p>
<p>• &quot;1&quot;: Enable 3D acceleration, using the default renderer. (default)</p>
<p>• &quot;X&quot;: Enable 3D acceleration, using X where X is one of the valid rendering drivers. (e.g. &quot;direct3d&quot;, &quot;opengl&quot;, etc.)</p>
<p>This hint should be set before calling <b>SDL_GetWindowSurface</b>()</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
