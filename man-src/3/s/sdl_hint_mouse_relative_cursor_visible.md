---
title: "SDL_HINT_MOUSE_RELATIVE_CURSOR_VISIBLE(3)"
name: "sdl_hint_mouse_relative_cursor_visible"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_mouse_relative_cursor_visible/"
description: "SDL_HINT_MOUSE_RELATIVE_CURSOR_VISIBLE – A variable controlling whether the hardware cursor stays visible when relative mode is active."
---

<p>SDL_HINT_MOUSE_RELATIVE_CURSOR_VISIBLE – A variable controlling whether the hardware cursor stays visible when relative mode is active.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_MOUSE_RELATIVE_CURSOR_VISIBLE "SDL_MOUSE_RELATIVE_CURSOR_VISIBLE"</code></pre><h2>DESCRIPTION</h2>
<p>This variable can be set to the following values:</p>
<p>• &quot;0&quot;: The cursor will be hidden while relative mode is active (default)</p>
<p>• &quot;1&quot;: The cursor will remain visible while relative mode is active</p>
<p>Note that for systems without raw hardware inputs, relative mode is implemented using warping, so the hardware cursor will visibly warp between frames if this is enabled on those systems.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
