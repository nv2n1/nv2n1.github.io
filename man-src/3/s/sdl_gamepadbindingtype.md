---
title: "SDL_GamepadBindingType(3)"
name: "sdl_gamepadbindingtype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gamepadbindingtype/"
description: "SDL_GamepadBindingType – Types of gamepad control bindings."
---

<p>SDL_GamepadBindingType – Types of gamepad control bindings.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
typedef enum SDL_GamepadBindingType
{
    SDL_GAMEPAD_BINDTYPE_NONE = 0,
    SDL_GAMEPAD_BINDTYPE_BUTTON,
    SDL_GAMEPAD_BINDTYPE_AXIS,
    SDL_GAMEPAD_BINDTYPE_HAT
} SDL_GamepadBindingType;</code></pre><h2>DESCRIPTION</h2>
<p>A gamepad is a collection of bindings that map arbitrary joystick buttons, axes and hat switches to specific positions on a generic console-style gamepad. This enum is used as part of <b>SDL_GamepadBinding</b> to specify those mappings.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
