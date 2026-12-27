---
title: "SDL_HINT_RENDER_METAL_PREFER_LOW_POWER_DEVICE(3)"
name: "sdl_hint_render_metal_prefer_low_power_device"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_render_metal_prefer_low_power_device/"
description: "SDL_HINT_RENDER_METAL_PREFER_LOW_POWER_DEVICE – A variable controlling whether the Metal render driver select low power device over default one."
---

<p>SDL_HINT_RENDER_METAL_PREFER_LOW_POWER_DEVICE – A variable controlling whether the Metal render driver select low power device over default one.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_RENDER_METAL_PREFER_LOW_POWER_DEVICE "SDL_RENDER_METAL_PREFER_LOW_POWER_DEVICE"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Use the preferred OS device. (default)</p>
<p>• &quot;1&quot;: Select a low power device.</p>
<p>This hint should be set before creating a renderer.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
