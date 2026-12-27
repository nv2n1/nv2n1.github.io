---
title: "SDL_PenDeviceType(3)"
name: "sdl_pendevicetype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_pendevicetype/"
description: "SDL_PenDeviceType – An enum that describes the type of a pen device."
---

<p>SDL_PenDeviceType – An enum that describes the type of a pen device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pen.h&gt;
typedef enum SDL_PenDeviceType
{
    SDL_PEN_DEVICE_TYPE_INVALID = -1, /**&lt; Not a valid pen device. */
    SDL_PEN_DEVICE_TYPE_UNKNOWN,      /**&lt; Don't know specifics of this pen. */
    SDL_PEN_DEVICE_TYPE_DIRECT,       /**&lt; Pen touches display. */
    SDL_PEN_DEVICE_TYPE_INDIRECT      /**&lt; Pen touches something that isn't the display. */
} SDL_PenDeviceType;</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;direct&quot; device is a pen that touches a graphic display (like an Apple Pencil on an iPad's screen). &quot;Indirect&quot; devices touch an external tablet surface that is connected to the machine but is not a display (like a lower-end Wacom tablet connected over USB).</p>
<p>Apps may use this information to decide if they should draw a cursor; if the pen is touching the screen directly, a cursor doesn't make sense and can be in the way, but becomes necessary for indirect devices to know where on the display they are interacting.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.4.0.</p>
