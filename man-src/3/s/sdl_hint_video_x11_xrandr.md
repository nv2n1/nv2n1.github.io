---
title: "SDL_HINT_VIDEO_X11_XRANDR(3)"
name: "sdl_hint_video_x11_xrandr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_x11_xrandr/"
description: "SDL_HINT_VIDEO_X11_XRANDR – A variable controlling whether the X11 XRandR extension should be used."
---

<p>SDL_HINT_VIDEO_X11_XRANDR – A variable controlling whether the X11 XRandR extension should be used.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_X11_XRANDR "SDL_VIDEO_X11_XRANDR"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Disable XRandR.</p>
<p>• &quot;1&quot;: Enable XRandR. (default)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
