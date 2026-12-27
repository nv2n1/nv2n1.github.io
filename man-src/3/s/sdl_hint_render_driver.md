---
title: "SDL_HINT_RENDER_DRIVER(3)"
name: "sdl_hint_render_driver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_render_driver/"
description: "SDL_HINT_RENDER_DRIVER – A variable specifying which render driver to use."
---

<p>SDL_HINT_RENDER_DRIVER – A variable specifying which render driver to use.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_RENDER_DRIVER "SDL_RENDER_DRIVER"</code></pre><h2>DESCRIPTION</h2>
<p>If the application doesn't pick a specific renderer to use, this variable specifies the name of the preferred renderer. If the preferred renderer can't be initialized, creating a renderer will fail.</p>
<p>This variable is case insensitive and can be set to the following values:</p>
<p>• &quot;direct3d&quot;</p>
<p>• &quot;direct3d11&quot;</p>
<p>• &quot;direct3d12&quot;</p>
<p>• &quot;opengl&quot;</p>
<p>• &quot;opengles2&quot;</p>
<p>• &quot;opengles&quot;</p>
<p>• &quot;metal&quot;</p>
<p>• &quot;vulkan&quot;</p>
<p>• &quot;gpu&quot;</p>
<p>• &quot;software&quot;</p>
<p>This hint accepts a comma-separated list of driver names, and each will be tried in the order listed when creating a renderer until one succeeds or all of them fail.</p>
<p>The default varies by platform, but it's the first one in the list that is available on the current platform.</p>
<p>This hint should be set before creating a renderer.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
