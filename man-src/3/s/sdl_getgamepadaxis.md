---
title: "SDL_GetGamepadAxis(3)"
name: "sdl_getgamepadaxis"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadaxis/"
description: "SDL_GetGamepadAxis – Get the current state of an axis control on a gamepad."
---

<p>SDL_GetGamepadAxis – Get the current state of an axis control on a gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
Sint16 SDL_GetGamepadAxis(SDL_Gamepad *gamepad, SDL_GamepadAxis axis);</code></pre><h2>DESCRIPTION</h2>
<p>The axis indices start at index 0.</p>
<p>For thumbsticks, the state is a value ranging from -32768 (up/left) to 32767 (down/right).</p>
<p>Triggers range from 0 when released to 32767 when fully pressed, and never return a negative value. Note that this differs from the value reported by the lower-level <b>SDL_GetJoystickAxis</b>(), which normally uses the full range.</p>
<p>Note that for invalid gamepads or axes, this will return 0. Zero is also a valid value in normal operation; usually it means a centered axis.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>a gamepad.</dd> 
<dt><i>axis</i></dt> 
<dd>an axis index (one of the <b>SDL_GamepadAxis</b> values).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns axis state.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GamepadHasAxis</b>(3), <b>SDL_GetGamepadButton</b>(3)</p>
