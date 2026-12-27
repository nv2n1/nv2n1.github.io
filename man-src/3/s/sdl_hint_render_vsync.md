---
title: "SDL_HINT_RENDER_VSYNC(3)"
name: "sdl_hint_render_vsync"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_render_vsync/"
description: "SDL_HINT_RENDER_VSYNC – A variable controlling whether updates to the SDL screen surface should be synchronized with the vertical refresh, to avoid tearing."
---

<p>SDL_HINT_RENDER_VSYNC – A variable controlling whether updates to the SDL screen surface should be synchronized with the vertical refresh, to avoid tearing.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_RENDER_VSYNC "SDL_RENDER_VSYNC"</code></pre><h2>DESCRIPTION</h2>
<p>This hint overrides the application preference when creating a renderer.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Disable vsync. (default)</p>
<p>• &quot;1&quot;: Enable vsync.</p>
<p>This hint should be set before creating a renderer.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
