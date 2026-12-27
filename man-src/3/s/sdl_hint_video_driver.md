---
title: "SDL_HINT_VIDEO_DRIVER(3)"
name: "sdl_hint_video_driver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_driver/"
description: "SDL_HINT_VIDEO_DRIVER – A variable that specifies a video backend to use."
---

<p>SDL_HINT_VIDEO_DRIVER – A variable that specifies a video backend to use.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_DRIVER "SDL_VIDEO_DRIVER"</code></pre><h2>DESCRIPTION</h2>
<p>By default, SDL will try all available video backends in a reasonable order until it finds one that can work, but this hint allows the app or user to force a specific target, such as &quot;x11&quot; if, say, you are on Wayland but want to try talking to the X server instead.</p>
<p>This hint accepts a comma-separated list of driver names, and each will be tried in the order listed during init, until one succeeds or all of them fail.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
