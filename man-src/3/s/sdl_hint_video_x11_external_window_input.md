---
title: "SDL_HINT_VIDEO_X11_EXTERNAL_WINDOW_INPUT(3)"
name: "sdl_hint_video_x11_external_window_input"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_x11_external_window_input/"
description: "SDL_HINT_VIDEO_X11_EXTERNAL_WINDOW_INPUT – A variable controlling whether SDL should call XSelectInput() to enable input events on X11 windows wrapped by SDL windows."
---

<p>SDL_HINT_VIDEO_X11_EXTERNAL_WINDOW_INPUT – A variable controlling whether SDL should call XSelectInput() to enable input events on X11 windows wrapped by SDL windows.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_X11_EXTERNAL_WINDOW_INPUT "SDL_VIDEO_X11_EXTERNAL_WINDOW_INPUT"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Don't call XSelectInput(), assuming the native window code has done it already.</p>
<p>• &quot;1&quot;: Call XSelectInput() to enable input events. (default)</p>
<p>This hint should be set before creating a window.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.10.</p>
