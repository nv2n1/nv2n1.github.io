---
title: "SDL_HINT_EMSCRIPTEN_CANVAS_SELECTOR(3)"
name: "sdl_hint_emscripten_canvas_selector"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_emscripten_canvas_selector/"
description: "SDL_HINT_EMSCRIPTEN_CANVAS_SELECTOR – Specify the CSS selector used for the \"default\" window/canvas."
---

<p>SDL_HINT_EMSCRIPTEN_CANVAS_SELECTOR – Specify the CSS selector used for the &quot;default&quot; window/canvas.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_EMSCRIPTEN_CANVAS_SELECTOR "SDL_EMSCRIPTEN_CANVAS_SELECTOR"</code></pre><h2>DESCRIPTION</h2>
<p>This hint only applies to the emscripten platform.</p>
<p>This hint should be set before creating a window.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
