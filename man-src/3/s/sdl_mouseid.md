---
title: "SDL_MouseID(3)"
name: "sdl_mouseid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_mouseid/"
description: "SDL_MouseID – This is a unique ID for a mouse for the time it is connected to the system, and is never reused for the lifetime of the application."
---

<p>SDL_MouseID – This is a unique ID for a mouse for the time it is connected to the system, and is never reused for the lifetime of the application.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
typedef Uint32 SDL_MouseID;</code></pre><h2>DESCRIPTION</h2>
<p>If the mouse is disconnected and reconnected, it will get a new ID.</p>
<p>The value 0 is an invalid ID.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
