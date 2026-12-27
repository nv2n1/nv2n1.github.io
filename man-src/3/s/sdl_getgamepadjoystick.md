---
title: "SDL_GetGamepadJoystick(3)"
name: "sdl_getgamepadjoystick"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadjoystick/"
description: "SDL_GetGamepadJoystick – Get the underlying joystick from a gamepad."
---

<p>SDL_GetGamepadJoystick – Get the underlying joystick from a gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
SDL_Joystick * SDL_GetGamepadJoystick(SDL_Gamepad *gamepad);</code></pre><h2>DESCRIPTION</h2>
<p>This function will give you a <b>SDL_Joystick</b> object, which allows you to use the <b>SDL_Joystick</b> functions with a <b>SDL_Gamepad</b> object. This would be useful for getting a joystick's position at any given time, even if it hasn't moved (moving it would produce an event, which would have the axis' value).</p>
<p>The pointer returned is owned by the <b>SDL_Gamepad</b>. You should not call <b>SDL_CloseJoystick</b>() on it, for example, since doing so will likely cause SDL to crash.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>the gamepad object that you want to get a joystick from.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an <b>SDL_Joystick</b> object, or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
