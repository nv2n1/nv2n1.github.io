---
title: "SDL_HINT_VIDEO_METAL_AUTO_RESIZE_DRAWABLE(3)"
name: "sdl_hint_video_metal_auto_resize_drawable"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_metal_auto_resize_drawable/"
description: "SDL_HINT_VIDEO_METAL_AUTO_RESIZE_DRAWABLE – A variable indicating whether the metal layer drawable size should be updated for the SDL_EVENT_WINDOW_PIXEL_SIZE_CHANGED event on macOS."
---

<p>SDL_HINT_VIDEO_METAL_AUTO_RESIZE_DRAWABLE – A variable indicating whether the metal layer drawable size should be updated for the <b>SDL_EVENT_WINDOW_PIXEL_SIZE_CHANGED</b> event on macOS.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_METAL_AUTO_RESIZE_DRAWABLE "SDL_VIDEO_METAL_AUTO_RESIZE_DRAWABLE"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: the metal layer drawable size will not be updated on the <b>SDL_EVENT_WINDOW_PIXEL_SIZE_CHANGED</b> event.</p>
<p>• &quot;1&quot;: the metal layer drawable size will be updated on the <b>SDL_EVENT_WINDOW_PIXEL_SIZE_CHANGED</b> event. (default)</p>
<p>This hint should be set before <b>SDL_Metal_CreateView</b> called.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.4.0.</p>
