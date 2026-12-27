---
title: "SDL_GamepadAxisEvent(3)"
name: "sdl_gamepadaxisevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gamepadaxisevent/"
description: "SDL_GamepadAxisEvent – Gamepad axis motion event structure (event.gaxis.*)"
---

<p>SDL_GamepadAxisEvent – Gamepad axis motion event structure (event.gaxis.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_GamepadAxisEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_GAMEPAD_AXIS_MOTION */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_JoystickID which; /**&lt; The joystick instance id */
    Uint8 axis;         /**&lt; The gamepad axis (SDL_GamepadAxis) */
    Uint8 padding1;
    Uint8 padding2;
    Uint8 padding3;
    Sint16 value;       /**&lt; The axis value (range: -32768 to 32767) */
    Uint16 padding4;
} SDL_GamepadAxisEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
