---
title: "SDL_GamepadSensorEvent(3)"
name: "sdl_gamepadsensorevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gamepadsensorevent/"
description: "SDL_GamepadSensorEvent – Gamepad sensor event structure (event.gsensor.*)"
---

<p>SDL_GamepadSensorEvent – Gamepad sensor event structure (event.gsensor.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_GamepadSensorEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_GAMEPAD_SENSOR_UPDATE */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_JoystickID which; /**&lt; The joystick instance id */
    Sint32 sensor;      /**&lt; The type of the sensor, one of the values of SDL_SensorType */
    float data[3];      /**&lt; Up to 3 values from the sensor, as defined in SDL_sensor.h */
    Uint64 sensor_timestamp; /**&lt; The timestamp of the sensor reading in nanoseconds, not necessarily synchronized with the system clock */
} SDL_GamepadSensorEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
