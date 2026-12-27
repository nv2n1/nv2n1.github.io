---
title: "SDL_GetSensorNonPortableType(3)"
name: "sdl_getsensornonportabletype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsensornonportabletype/"
description: "SDL_GetSensorNonPortableType – Get the platform dependent type of a sensor."
---

<p>SDL_GetSensorNonPortableType – Get the platform dependent type of a sensor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_sensor.h&gt;
int SDL_GetSensorNonPortableType(SDL_Sensor *sensor);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sensor</i></dt> 
<dd>the <b>SDL_Sensor</b> object to inspect.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the sensor platform dependent type, or -1 if <b>sensor</b> is NULL.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
