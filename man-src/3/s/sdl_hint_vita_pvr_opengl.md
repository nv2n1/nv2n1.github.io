---
title: "SDL_HINT_VITA_PVR_OPENGL(3)"
name: "sdl_hint_vita_pvr_opengl"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_vita_pvr_opengl/"
description: "SDL_HINT_VITA_PVR_OPENGL – A variable controlling whether OpenGL should be used instead of OpenGL ES on the PlayStation Vita."
---

<p>SDL_HINT_VITA_PVR_OPENGL – A variable controlling whether OpenGL should be used instead of OpenGL ES on the PlayStation Vita.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VITA_PVR_OPENGL "SDL_VITA_PVR_OPENGL"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Use OpenGL ES. (default)</p>
<p>• &quot;1&quot;: Use OpenGL.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
