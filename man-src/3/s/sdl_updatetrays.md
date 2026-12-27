---
title: "SDL_UpdateTrays(3)"
name: "sdl_updatetrays"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_updatetrays/"
description: "SDL_UpdateTrays – Update the trays."
---

<p>SDL_UpdateTrays – Update the trays.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
void SDL_UpdateTrays(void);</code></pre><h2>DESCRIPTION</h2>
<p>This is called automatically by the event loop and is only needed if you're using trays but aren't handling SDL events.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
