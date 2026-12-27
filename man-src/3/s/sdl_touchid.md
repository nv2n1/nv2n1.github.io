---
title: "SDL_TouchID(3)"
name: "sdl_touchid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_touchid/"
description: "SDL_TouchID – A unique ID for a touch device."
---

<p>SDL_TouchID – A unique ID for a touch device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_touch.h&gt;
typedef Uint64 SDL_TouchID;</code></pre><h2>DESCRIPTION</h2>
<p>This ID is valid for the time the device is connected to the system, and is never reused for the lifetime of the application.</p>
<p>The value 0 is an invalid ID.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
