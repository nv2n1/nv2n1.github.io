---
title: "SDL_HINT_CAMERA_DRIVER(3)"
name: "sdl_hint_camera_driver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_camera_driver/"
description: "SDL_HINT_CAMERA_DRIVER – A variable that decides what camera backend to use."
---

<p>SDL_HINT_CAMERA_DRIVER – A variable that decides what camera backend to use.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_CAMERA_DRIVER "SDL_CAMERA_DRIVER"</code></pre><h2>DESCRIPTION</h2>
<p>By default, SDL will try all available camera backends in a reasonable order until it finds one that can work, but this hint allows the app or user to force a specific target, such as &quot;directshow&quot; if, say, you are on Windows Media Foundations but want to try DirectShow instead.</p>
<p>The default value is unset, in which case SDL will try to figure out the best camera backend on your behalf. This hint needs to be set before <b>SDL_Init</b>() is called to be useful.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
