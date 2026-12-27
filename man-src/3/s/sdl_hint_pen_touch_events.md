---
title: "SDL_HINT_PEN_TOUCH_EVENTS(3)"
name: "sdl_hint_pen_touch_events"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_pen_touch_events/"
description: "SDL_HINT_PEN_TOUCH_EVENTS – A variable controlling whether pen events should generate synthetic touch events."
---

<p>SDL_HINT_PEN_TOUCH_EVENTS – A variable controlling whether pen events should generate synthetic touch events.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_PEN_TOUCH_EVENTS "SDL_PEN_TOUCH_EVENTS"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Pen events will not generate touch events.</p>
<p>• &quot;1&quot;: Pen events will generate touch events. (default)</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
