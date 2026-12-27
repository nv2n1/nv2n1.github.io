---
title: "SDL_HINT_RENDER_LINE_METHOD(3)"
name: "sdl_hint_render_line_method"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_render_line_method/"
description: "SDL_HINT_RENDER_LINE_METHOD – A variable controlling how the 2D render API renders lines."
---

<p>SDL_HINT_RENDER_LINE_METHOD – A variable controlling how the 2D render API renders lines.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_RENDER_LINE_METHOD "SDL_RENDER_LINE_METHOD"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Use the default line drawing method (Bresenham's line algorithm)</p>
<p>• &quot;1&quot;: Use the driver point API using Bresenham's line algorithm (correct, draws many points)</p>
<p>• &quot;2&quot;: Use the driver line API (occasionally misses line endpoints based on hardware driver quirks</p>
<p>• &quot;3&quot;: Use the driver geometry API (correct, draws thicker diagonal lines)</p>
<p>This hint should be set before creating a renderer.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
