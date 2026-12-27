---
title: "SDL_GetGamepadProperties(3)"
name: "sdl_getgamepadproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadproperties/"
description: "SDL_GetGamepadProperties – Get the properties associated with an opened gamepad."
---

<p>SDL_GetGamepadProperties – Get the properties associated with an opened gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
SDL_PropertiesID SDL_GetGamepadProperties(SDL_Gamepad *gamepad);</code></pre><h2>DESCRIPTION</h2>
<p>These properties are shared with the underlying joystick object.</p>
<p>The following read-only properties are provided by SDL:</p>
<p>• <b>SDL_PROP_GAMEPAD_CAP_MONO_LED_BOOLEAN</b>: true if this gamepad has an LED that has adjustable brightness</p>
<p>• <b>SDL_PROP_GAMEPAD_CAP_RGB_LED_BOOLEAN</b>: true if this gamepad has an LED that has adjustable color</p>
<p>• <b>SDL_PROP_GAMEPAD_CAP_PLAYER_LED_BOOLEAN</b>: true if this gamepad has a player LED</p>
<p>• <b>SDL_PROP_GAMEPAD_CAP_RUMBLE_BOOLEAN</b>: true if this gamepad has left/right rumble</p>
<p>• <b>SDL_PROP_GAMEPAD_CAP_TRIGGER_RUMBLE_BOOLEAN</b>: true if this gamepad has simple trigger rumble</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>a gamepad identifier previously returned by <b>SDL_OpenGamepad</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid property ID on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
