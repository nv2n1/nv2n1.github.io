---
title: "SDL_GamepadAxis(3)"
name: "sdl_gamepadaxis"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gamepadaxis/"
description: "SDL_GamepadAxis – The list of axes available on a gamepad"
---

<p>SDL_GamepadAxis – The list of axes available on a gamepad</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
typedef enum SDL_GamepadAxis
{
    SDL_GAMEPAD_AXIS_INVALID = -1,
    SDL_GAMEPAD_AXIS_LEFTX,
    SDL_GAMEPAD_AXIS_LEFTY,
    SDL_GAMEPAD_AXIS_RIGHTX,
    SDL_GAMEPAD_AXIS_RIGHTY,
    SDL_GAMEPAD_AXIS_LEFT_TRIGGER,
    SDL_GAMEPAD_AXIS_RIGHT_TRIGGER,
    SDL_GAMEPAD_AXIS_COUNT
} SDL_GamepadAxis;</code></pre><h2>DESCRIPTION</h2>
<p>Thumbstick axis values range from <b>SDL_JOYSTICK_AXIS_MIN</b> to <b>SDL_JOYSTICK_AXIS_MAX</b>, and are centered within ~8000 of zero, though advanced UI will allow users to set or autodetect the dead zone, which varies between gamepads.</p>
<p>Trigger axis values range from 0 (released) to <b>SDL_JOYSTICK_AXIS_MAX</b> (fully pressed) when reported by <b>SDL_GetGamepadAxis</b>(). Note that this is not the same range that will be reported by the lower-level <b>SDL_GetJoystickAxis</b>().</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
