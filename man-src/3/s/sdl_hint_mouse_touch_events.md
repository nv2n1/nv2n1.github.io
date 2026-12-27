---
title: "SDL_HINT_MOUSE_TOUCH_EVENTS(3)"
name: "sdl_hint_mouse_touch_events"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_mouse_touch_events/"
description: "SDL_HINT_MOUSE_TOUCH_EVENTS – A variable controlling whether mouse events should generate synthetic touch events."
---

<p>SDL_HINT_MOUSE_TOUCH_EVENTS – A variable controlling whether mouse events should generate synthetic touch events.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_MOUSE_TOUCH_EVENTS "SDL_MOUSE_TOUCH_EVENTS"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Mouse events will not generate touch events. (default for desktop platforms)</p>
<p>• &quot;1&quot;: Mouse events will generate touch events. (default for mobile platforms, such as Android and iOS)</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
