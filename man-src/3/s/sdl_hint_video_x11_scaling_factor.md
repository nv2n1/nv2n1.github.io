---
title: "SDL_HINT_VIDEO_X11_SCALING_FACTOR(3)"
name: "sdl_hint_video_x11_scaling_factor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_x11_scaling_factor/"
description: "SDL_HINT_VIDEO_X11_SCALING_FACTOR – A variable forcing the content scaling factor for X11 displays."
---

<p>SDL_HINT_VIDEO_X11_SCALING_FACTOR – A variable forcing the content scaling factor for X11 displays.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_X11_SCALING_FACTOR "SDL_VIDEO_X11_SCALING_FACTOR"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to a floating point value in the range 1.0-10.0f</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
