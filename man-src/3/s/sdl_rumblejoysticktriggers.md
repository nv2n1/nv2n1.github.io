---
title: "SDL_RumbleJoystickTriggers(3)"
name: "sdl_rumblejoysticktriggers"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_rumblejoysticktriggers/"
description: "SDL_RumbleJoystickTriggers – Start a rumble effect in the joystick's triggers."
---

<p>SDL_RumbleJoystickTriggers – Start a rumble effect in the joystick's triggers.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
bool SDL_RumbleJoystickTriggers(SDL_Joystick *joystick, Uint16 left_rumble, Uint16 right_rumble, Uint32 duration_ms);</code></pre><h2>DESCRIPTION</h2>
<p>Each call to this function cancels any previous trigger rumble effect, and calling it with 0 intensity stops any rumbling.</p>
<p>Note that this is rumbling of the _triggers_ and not the game controller as a whole. This is currently only supported on Xbox One controllers. If you want the (more common) whole-controller rumble, use <b>SDL_RumbleJoystick</b>() instead.</p>
<p>This function requires you to process SDL events or call <b>SDL_UpdateJoysticks</b>() to update rumble state.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>the joystick to vibrate.</dd> 
<dt><i>left_rumble</i></dt> 
<dd>the intensity of the left trigger rumble motor, from 0 to 0xFFFF.</dd> 
<dt><i>right_rumble</i></dt> 
<dd>the intensity of the right trigger rumble motor, from 0 to 0xFFFF.</dd> 
<dt><i>duration_ms</i></dt> 
<dd>the duration of the rumble effect, in milliseconds.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RumbleJoystick</b>(3)</p>
