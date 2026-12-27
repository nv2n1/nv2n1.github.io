---
title: "SDL_HINT_VIDEO_DOUBLE_BUFFER(3)"
name: "sdl_hint_video_double_buffer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_double_buffer/"
description: "SDL_HINT_VIDEO_DOUBLE_BUFFER – Tell the video driver that we only want a double buffer."
---

<p>SDL_HINT_VIDEO_DOUBLE_BUFFER – Tell the video driver that we only want a double buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_DOUBLE_BUFFER "SDL_VIDEO_DOUBLE_BUFFER"</code></pre><h2>DESCRIPTION</h2>
<p>By default, most lowlevel 2D APIs will use a triple buffer scheme that wastes no CPU time on waiting for vsync after issuing a flip, but introduces a frame of latency. On the other hand, using a double buffer scheme instead is recommended for cases where low latency is an important factor because we save a whole frame of latency.</p>
<p>We do so by waiting for vsync immediately after issuing a flip, usually just after eglSwapBuffers call in the backend's *_SwapWindow function.</p>
<p>This hint is currently supported on the following drivers:</p>
<p>• Raspberry Pi (raspberrypi)</p>
<p>• Wayland (wayland)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
