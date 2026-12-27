---
title: "SDL_VirtualJoystickSensorDesc(3)"
name: "sdl_virtualjoysticksensordesc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_virtualjoysticksensordesc/"
description: "SDL_VirtualJoystickSensorDesc – The structure that describes a virtual joystick sensor."
---

<p>SDL_VirtualJoystickSensorDesc – The structure that describes a virtual joystick sensor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
typedef struct SDL_VirtualJoystickSensorDesc
{
    SDL_SensorType type;    /**&lt; the type of this sensor */
    float rate;             /**&lt; the update frequency of this sensor, may be 0.0f */
} SDL_VirtualJoystickSensorDesc;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_VirtualJoystickDesc</b>(3type)</p>
