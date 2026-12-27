---
title: "SDL_JoystickID(3)"
name: "sdl_joystickid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_joystickid/"
description: "SDL_JoystickID – This is a unique ID for a joystick for the time it is connected to the system, and is never reused for the lifetime of the application."
---

<p>SDL_JoystickID – This is a unique ID for a joystick for the time it is connected to the system, and is never reused for the lifetime of the application.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
typedef Uint32 SDL_JoystickID;</code></pre><h2>DESCRIPTION</h2>
<p>If the joystick is disconnected and reconnected, it will get a new ID.</p>
<p>The value 0 is an invalid ID.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
