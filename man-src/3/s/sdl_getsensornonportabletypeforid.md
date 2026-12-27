---
title: "SDL_GetSensorNonPortableTypeForID(3)"
name: "sdl_getsensornonportabletypeforid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsensornonportabletypeforid/"
description: "SDL_GetSensorNonPortableTypeForID – Get the platform dependent type of a sensor."
---

<p>SDL_GetSensorNonPortableTypeForID – Get the platform dependent type of a sensor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_sensor.h&gt;
int SDL_GetSensorNonPortableTypeForID(SDL_SensorID instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>This can be called before any sensors are opened.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the sensor instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the sensor platform dependent type, or -1 if <b>instance_id</b> is not valid.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
