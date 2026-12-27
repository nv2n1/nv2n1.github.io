---
title: "SDL_KeyboardID(3)"
name: "sdl_keyboardid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_keyboardid/"
description: "SDL_KeyboardID – This is a unique ID for a keyboard for the time it is connected to the system, and is never reused for the lifetime of the application."
---

<p>SDL_KeyboardID – This is a unique ID for a keyboard for the time it is connected to the system, and is never reused for the lifetime of the application.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
typedef Uint32 SDL_KeyboardID;</code></pre><h2>DESCRIPTION</h2>
<p>If the keyboard is disconnected and reconnected, it will get a new ID.</p>
<p>The value 0 is an invalid ID.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
