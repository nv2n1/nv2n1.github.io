---
title: "SDL_HINT_VIDEO_X11_NET_WM_PING(3)"
name: "sdl_hint_video_x11_net_wm_ping"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_x11_net_wm_ping/"
description: "SDL_HINT_VIDEO_X11_NET_WM_PING – A variable controlling whether the X11 _NET_WM_PING protocol should be supported."
---

<p>SDL_HINT_VIDEO_X11_NET_WM_PING – A variable controlling whether the X11 _NET_WM_PING protocol should be supported.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_X11_NET_WM_PING "SDL_VIDEO_X11_NET_WM_PING"</code></pre><h2>DESCRIPTION</h2>
<p>By default SDL will use _NET_WM_PING, but for applications that know they will not always be able to respond to ping requests in a timely manner they can turn it off to avoid the window manager thinking the app is hung.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Disable _NET_WM_PING.</p>
<p>• &quot;1&quot;: Enable _NET_WM_PING. (default)</p>
<p>This hint should be set before creating a window.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
