---
title: "SDL_OpenHapticFromJoystick(3)"
name: "sdl_openhapticfromjoystick"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_openhapticfromjoystick/"
description: "SDL_OpenHapticFromJoystick – Open a haptic device for use from a joystick device."
---

<p>SDL_OpenHapticFromJoystick – Open a haptic device for use from a joystick device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
SDL_Haptic * SDL_OpenHapticFromJoystick(SDL_Joystick *joystick);</code></pre><h2>DESCRIPTION</h2>
<p>You must still close the haptic device separately. It will not be closed with the joystick.</p>
<p>When opened from a joystick you should first close the haptic device before closing the joystick device. If not, on some implementations the haptic device will also get unallocated and you'll be unable to use force feedback on that device.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>the <b>SDL_Joystick</b> to create a haptic device from.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid haptic device identifier on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CloseHaptic</b>(3), <b>SDL_IsJoystickHaptic</b>(3)</p>
