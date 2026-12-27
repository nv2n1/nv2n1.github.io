---
title: "SDL_HINT_DISPLAY_USABLE_BOUNDS(3)"
name: "sdl_hint_display_usable_bounds"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_display_usable_bounds/"
description: "SDL_HINT_DISPLAY_USABLE_BOUNDS – Override for SDL_GetDisplayUsableBounds()."
---

<p>SDL_HINT_DISPLAY_USABLE_BOUNDS – Override for <b>SDL_GetDisplayUsableBounds</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_DISPLAY_USABLE_BOUNDS "SDL_DISPLAY_USABLE_BOUNDS"</code></pre><h2>DESCRIPTION</h2>
<p>If set, this hint will override the expected results for <b>SDL_GetDisplayUsableBounds</b>() for display index 0. Generally you don't want to do this, but this allows an embedded system to request that some of the screen be reserved for other uses when paired with a well-behaved application.</p>
<p>The contents of this hint must be 4 comma-separated integers, the first is the bounds x, then y, width and height, in that order.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
