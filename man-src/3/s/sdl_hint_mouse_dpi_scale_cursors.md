---
title: "SDL_HINT_MOUSE_DPI_SCALE_CURSORS(3)"
name: "sdl_hint_mouse_dpi_scale_cursors"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_mouse_dpi_scale_cursors/"
description: "SDL_HINT_MOUSE_DPI_SCALE_CURSORS – A variable setting whether we should scale cursors by the current display scale."
---

<p>SDL_HINT_MOUSE_DPI_SCALE_CURSORS – A variable setting whether we should scale cursors by the current display scale.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_MOUSE_DPI_SCALE_CURSORS "SDL_MOUSE_DPI_SCALE_CURSORS"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Cursors will not change size based on the display content scale. (default)</p>
<p>• &quot;1&quot;: Cursors will automatically match the display content scale (e.g. a 2x sized cursor will be used when the window is on a monitor with 200% scale). This is currently implemented on Windows.</p>
<p>This hint needs to be set before creating cursors.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.4.0.</p>
