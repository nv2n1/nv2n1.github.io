---
title: "SDL_HINT_TOUCH_MOUSE_EVENTS(3)"
name: "sdl_hint_touch_mouse_events"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_touch_mouse_events/"
description: "SDL_HINT_TOUCH_MOUSE_EVENTS – A variable controlling whether touch events should generate synthetic mouse events."
---

<p>SDL_HINT_TOUCH_MOUSE_EVENTS – A variable controlling whether touch events should generate synthetic mouse events.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_TOUCH_MOUSE_EVENTS "SDL_TOUCH_MOUSE_EVENTS"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Touch events will not generate mouse events.</p>
<p>• &quot;1&quot;: Touch events will generate mouse events. (default)</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
