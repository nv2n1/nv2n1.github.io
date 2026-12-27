---
title: "SDL_SensorEvent(3)"
name: "sdl_sensorevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_sensorevent/"
description: "SDL_SensorEvent – Sensor event structure (event.sensor.*)"
---

<p>SDL_SensorEvent – Sensor event structure (event.sensor.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_SensorEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_SENSOR_UPDATE */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_SensorID which; /**&lt; The instance ID of the sensor */
    float data[6];      /**&lt; Up to 6 values from the sensor - additional values can be queried using SDL_GetSensorData() */
    Uint64 sensor_timestamp; /**&lt; The timestamp of the sensor reading in nanoseconds, not necessarily synchronized with the system clock */
} SDL_SensorEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
