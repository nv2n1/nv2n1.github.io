---
title: "SDL_HINT_GAMECONTROLLER_SENSOR_FUSION(3)"
name: "sdl_hint_gamecontroller_sensor_fusion"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_gamecontroller_sensor_fusion/"
description: "SDL_HINT_GAMECONTROLLER_SENSOR_FUSION – A variable that controls whether the device's built-in accelerometer and gyro should be used as sensors for gamepads."
---

<p>SDL_HINT_GAMECONTROLLER_SENSOR_FUSION – A variable that controls whether the device's built-in accelerometer and gyro should be used as sensors for gamepads.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_GAMECONTROLLER_SENSOR_FUSION "SDL_GAMECONTROLLER_SENSOR_FUSION"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Sensor fusion is disabled</p>
<p>• &quot;1&quot;: Sensor fusion is enabled for all controllers that lack sensors</p>
<p>Or the variable can be a comma separated list of USB VID/PID pairs in hexadecimal form, e.g.</p>
<p>0xAAAA/0xBBBB,0xCCCC/0xDDDD</p>
<p>The variable can also take the form of &quot;@file&quot;, in which case the named file will be loaded and interpreted as the value of the variable.</p>
<p>This hint should be set before a gamepad is opened.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
