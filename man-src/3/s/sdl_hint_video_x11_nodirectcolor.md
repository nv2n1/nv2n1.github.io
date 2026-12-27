---
title: "SDL_HINT_VIDEO_X11_NODIRECTCOLOR(3)"
name: "sdl_hint_video_x11_nodirectcolor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_x11_nodirectcolor/"
description: "SDL_HINT_VIDEO_X11_NODIRECTCOLOR – A variable controlling whether SDL uses DirectColor visuals."
---

<p>SDL_HINT_VIDEO_X11_NODIRECTCOLOR – A variable controlling whether SDL uses DirectColor visuals.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_X11_NODIRECTCOLOR "SDL_VIDEO_X11_NODIRECTCOLOR"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Disable DirectColor visuals.</p>
<p>• &quot;1&quot;: Enable DirectColor visuals. (default)</p>
<p>This hint should be set before initializing the video subsystem.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
