---
title: "SDL_UpdateGamepads(3)"
name: "sdl_updategamepads"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_updategamepads/"
description: "SDL_UpdateGamepads – Manually pump gamepad updates if not using the loop."
---

<p>SDL_UpdateGamepads – Manually pump gamepad updates if not using the loop.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
void SDL_UpdateGamepads(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function is called automatically by the event loop if events are enabled. Under such circumstances, it will not be necessary to call this function.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
