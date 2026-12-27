---
title: "SDL_GetJoystickProperties(3)"
name: "sdl_getjoystickproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickproperties/"
description: "SDL_GetJoystickProperties – Get the properties associated with a joystick."
---

<p>SDL_GetJoystickProperties – Get the properties associated with a joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
SDL_PropertiesID SDL_GetJoystickProperties(SDL_Joystick *joystick);</code></pre><h2>DESCRIPTION</h2>
<p>The following read-only properties are provided by SDL:</p>
<p>• <b>SDL_PROP_JOYSTICK_CAP_MONO_LED_BOOLEAN</b>: true if this joystick has an LED that has adjustable brightness</p>
<p>• <b>SDL_PROP_JOYSTICK_CAP_RGB_LED_BOOLEAN</b>: true if this joystick has an LED that has adjustable color</p>
<p>• <b>SDL_PROP_JOYSTICK_CAP_PLAYER_LED_BOOLEAN</b>: true if this joystick has a player LED</p>
<p>• <b>SDL_PROP_JOYSTICK_CAP_RUMBLE_BOOLEAN</b>: true if this joystick has left/right rumble</p>
<p>• <b>SDL_PROP_JOYSTICK_CAP_TRIGGER_RUMBLE_BOOLEAN</b>: true if this joystick has simple trigger rumble</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>the <b>SDL_Joystick</b> obtained from <b>SDL_OpenJoystick</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid property ID on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
