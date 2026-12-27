---
title: "SDL_HINT_VULKAN_DISPLAY(3)"
name: "sdl_hint_vulkan_display"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_vulkan_display/"
description: "SDL_HINT_VULKAN_DISPLAY – A variable overriding the display index used in SDL_Vulkan_CreateSurface()"
---

<p>SDL_HINT_VULKAN_DISPLAY – A variable overriding the display index used in <b>SDL_Vulkan_CreateSurface</b>()</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VULKAN_DISPLAY "SDL_VULKAN_DISPLAY"</code></pre><h2>DESCRIPTION</h2>
<p>The display index starts at 0, which is the default.</p>
<p>This hint should be set before calling <b>SDL_Vulkan_CreateSurface</b>()</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
