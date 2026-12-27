---
title: "SDL_HINT_RENDER_VULKAN_DEBUG(3)"
name: "sdl_hint_render_vulkan_debug"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_render_vulkan_debug/"
description: "SDL_HINT_RENDER_VULKAN_DEBUG – A variable controlling whether to enable Vulkan Validation Layers."
---

<p>SDL_HINT_RENDER_VULKAN_DEBUG – A variable controlling whether to enable Vulkan Validation Layers.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_RENDER_VULKAN_DEBUG "SDL_RENDER_VULKAN_DEBUG"</code></pre><h2>DESCRIPTION</h2>
<p>This variable can be set to the following values:</p>
<p>• &quot;0&quot;: Disable Validation Layer use</p>
<p>• &quot;1&quot;: Enable Validation Layer use</p>
<p>By default, SDL does not use Vulkan Validation Layers.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
