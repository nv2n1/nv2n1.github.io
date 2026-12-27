---
title: "SDL_GamepadDeviceEvent(3)"
name: "sdl_gamepaddeviceevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gamepaddeviceevent/"
description: "SDL_GamepadDeviceEvent – Gamepad device event structure (event.gdevice.*)"
---

<p>SDL_GamepadDeviceEvent – Gamepad device event structure (event.gdevice.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_GamepadDeviceEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_GAMEPAD_ADDED, SDL_EVENT_GAMEPAD_REMOVED, or SDL_EVENT_GAMEPAD_REMAPPED, SDL_EVENT_GAMEPAD_UPDATE_COMPLETE or SDL_EVENT_GAMEPAD_STEAM_HANDLE_UPDATED */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_JoystickID which;       /**&lt; The joystick instance id */
} SDL_GamepadDeviceEvent;</code></pre><h2>DESCRIPTION</h2>
<p>Joysticks that are supported gamepads receive both an <b>SDL_JoyDeviceEvent</b> and an <b>SDL_GamepadDeviceEvent</b>.</p>
<p>SDL will send GAMEPAD_ADDED events for joysticks that are already plugged in during <b>SDL_Init</b>() and are recognized as gamepads. It will also send events for joysticks that get gamepad mappings at runtime.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_JoyDeviceEvent</b>(3type)</p>
