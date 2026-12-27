---
title: "SDL_HINT_MOUSE_AUTO_CAPTURE(3)"
name: "sdl_hint_mouse_auto_capture"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_mouse_auto_capture/"
description: "SDL_HINT_MOUSE_AUTO_CAPTURE – A variable controlling whether the mouse is captured while mouse buttons are pressed."
---

<p>SDL_HINT_MOUSE_AUTO_CAPTURE – A variable controlling whether the mouse is captured while mouse buttons are pressed.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_MOUSE_AUTO_CAPTURE "SDL_MOUSE_AUTO_CAPTURE"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: The mouse is not captured while mouse buttons are pressed.</p>
<p>• &quot;1&quot;: The mouse is captured while mouse buttons are pressed.</p>
<p>By default the mouse is captured while mouse buttons are pressed so if the mouse is dragged outside the window, the application continues to receive mouse events until the button is released.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
