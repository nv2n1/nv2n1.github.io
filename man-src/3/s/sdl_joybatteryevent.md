---
title: "SDL_JoyBatteryEvent(3)"
name: "sdl_joybatteryevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_joybatteryevent/"
description: "SDL_JoyBatteryEvent – Joystick battery level change event structure (event.jbattery.*)"
---

<p>SDL_JoyBatteryEvent – Joystick battery level change event structure (event.jbattery.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_JoyBatteryEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_JOYSTICK_BATTERY_UPDATED */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_JoystickID which; /**&lt; The joystick instance id */
    SDL_PowerState state; /**&lt; The joystick battery state */
    int percent;          /**&lt; The joystick battery percent charge remaining */
} SDL_JoyBatteryEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
