---
title: "SDL_JoyDeviceEvent(3)"
name: "sdl_joydeviceevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_joydeviceevent/"
description: "SDL_JoyDeviceEvent – Joystick device event structure (event.jdevice.*)"
---

<p>SDL_JoyDeviceEvent – Joystick device event structure (event.jdevice.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_JoyDeviceEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_JOYSTICK_ADDED or SDL_EVENT_JOYSTICK_REMOVED or SDL_EVENT_JOYSTICK_UPDATE_COMPLETE */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_JoystickID which;       /**&lt; The joystick instance id */
} SDL_JoyDeviceEvent;</code></pre><h2>DESCRIPTION</h2>
<p>SDL will send JOYSTICK_ADDED events for devices that are already plugged in during <b>SDL_Init</b>.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GamepadDeviceEvent</b>(3type)</p>
