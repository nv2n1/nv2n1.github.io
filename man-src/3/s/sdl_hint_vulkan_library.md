---
title: "SDL_HINT_VULKAN_LIBRARY(3)"
name: "sdl_hint_vulkan_library"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_vulkan_library/"
description: "SDL_HINT_VULKAN_LIBRARY – Specify the Vulkan library to load."
---

<p>SDL_HINT_VULKAN_LIBRARY – Specify the Vulkan library to load.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VULKAN_LIBRARY "SDL_VULKAN_LIBRARY"</code></pre><h2>DESCRIPTION</h2>
<p>This hint should be set before creating a Vulkan window or calling <b>SDL_Vulkan_LoadLibrary</b>().</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
