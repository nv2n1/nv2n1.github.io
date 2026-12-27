---
title: "SDL_HINT_VIDEO_ALLOW_SCREENSAVER(3)"
name: "sdl_hint_video_allow_screensaver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_allow_screensaver/"
description: "SDL_HINT_VIDEO_ALLOW_SCREENSAVER – A variable controlling whether the screensaver is enabled."
---

<p>SDL_HINT_VIDEO_ALLOW_SCREENSAVER – A variable controlling whether the screensaver is enabled.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_ALLOW_SCREENSAVER "SDL_VIDEO_ALLOW_SCREENSAVER"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Disable screensaver. (default)</p>
<p>• &quot;1&quot;: Enable screensaver.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
