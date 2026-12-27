---
title: "SDL_HINT_VIDEO_X11_NET_WM_BYPASS_COMPOSITOR(3)"
name: "sdl_hint_video_x11_net_wm_bypass_compositor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_x11_net_wm_bypass_compositor/"
description: "SDL_HINT_VIDEO_X11_NET_WM_BYPASS_COMPOSITOR – A variable controlling whether the X11 _NET_WM_BYPASS_COMPOSITOR hint should be used."
---

<p>SDL_HINT_VIDEO_X11_NET_WM_BYPASS_COMPOSITOR – A variable controlling whether the X11 _NET_WM_BYPASS_COMPOSITOR hint should be used.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_X11_NET_WM_BYPASS_COMPOSITOR "SDL_VIDEO_X11_NET_WM_BYPASS_COMPOSITOR"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Disable _NET_WM_BYPASS_COMPOSITOR.</p>
<p>• &quot;1&quot;: Enable _NET_WM_BYPASS_COMPOSITOR. (default)</p>
<p>This hint should be set before creating a window.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
