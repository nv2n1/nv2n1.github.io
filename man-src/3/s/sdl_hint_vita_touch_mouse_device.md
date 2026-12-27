---
title: "SDL_HINT_VITA_TOUCH_MOUSE_DEVICE(3)"
name: "sdl_hint_vita_touch_mouse_device"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_vita_touch_mouse_device/"
description: "SDL_HINT_VITA_TOUCH_MOUSE_DEVICE – A variable controlling which touchpad should generate synthetic mouse events."
---

<p>SDL_HINT_VITA_TOUCH_MOUSE_DEVICE – A variable controlling which touchpad should generate synthetic mouse events.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VITA_TOUCH_MOUSE_DEVICE "SDL_VITA_TOUCH_MOUSE_DEVICE"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Only front touchpad should generate mouse events. (default)</p>
<p>• &quot;1&quot;: Only back touchpad should generate mouse events.</p>
<p>• &quot;2&quot;: Both touchpads should generate mouse events.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
