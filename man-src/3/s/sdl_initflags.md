---
title: "SDL_InitFlags(3)"
name: "sdl_initflags"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_initflags/"
description: "SDL_InitFlags – Initialization flags for SDL_Init and/or SDL_InitSubSystem"
---

<p>SDL_InitFlags – Initialization flags for <b>SDL_Init</b> and/or <b>SDL_InitSubSystem</b></p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_init.h&gt;
typedef Uint32 SDL_InitFlags;
#define SDL_INIT_AUDIO      0x00000010u /**&lt; `SDL_INIT_AUDIO` implies `SDL_INIT_EVENTS` */
#define SDL_INIT_VIDEO      0x00000020u /**&lt; `SDL_INIT_VIDEO` implies `SDL_INIT_EVENTS`, should be initialized on the main thread */
#define SDL_INIT_JOYSTICK   0x00000200u /**&lt; `SDL_INIT_JOYSTICK` implies `SDL_INIT_EVENTS` */
#define SDL_INIT_HAPTIC     0x00001000u
#define SDL_INIT_GAMEPAD    0x00002000u /**&lt; `SDL_INIT_GAMEPAD` implies `SDL_INIT_JOYSTICK` */
#define SDL_INIT_EVENTS     0x00004000u
#define SDL_INIT_SENSOR     0x00008000u /**&lt; `SDL_INIT_SENSOR` implies `SDL_INIT_EVENTS` */
#define SDL_INIT_CAMERA     0x00010000u /**&lt; `SDL_INIT_CAMERA` implies `SDL_INIT_EVENTS` */</code></pre><h2>DESCRIPTION</h2>
<p>These are the flags which may be passed to <b>SDL_Init</b>(). You should specify the subsystems which you will be using in your application.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_init/">SDL_Init</a></b>(3), <b><a href="/docs/linux/man/3-sdl_quit/">SDL_Quit</a></b>(3), <b><a href="/docs/linux/man/3-sdl_initsubsystem/">SDL_InitSubSystem</a></b>(3), <b><a href="/docs/linux/man/3-sdl_quitsubsystem/">SDL_QuitSubSystem</a></b>(3), <b><a href="/docs/linux/man/3-sdl_wasinit/">SDL_WasInit</a></b>(3)</p>
