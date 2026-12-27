---
title: "SDL_OpenHaptic(3)"
name: "sdl_openhaptic"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_openhaptic/"
description: "SDL_OpenHaptic – Open a haptic device for use."
---

<p>SDL_OpenHaptic – Open a haptic device for use.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
SDL_Haptic * SDL_OpenHaptic(SDL_HapticID instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>The index passed as an argument refers to the N'th haptic device on this system.</p>
<p>When opening a haptic device, its gain will be set to maximum and autocenter will be disabled. To modify these values use <b>SDL_SetHapticGain</b>() and <b>SDL_SetHapticAutocenter</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the haptic device instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the device identifier or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CloseHaptic</b>(3), <b>SDL_GetHaptics</b>(3), <b>SDL_OpenHapticFromJoystick</b>(3), <b>SDL_OpenHapticFromMouse</b>(3), <b>SDL_SetHapticAutocenter</b>(3), <b>SDL_SetHapticGain</b>(3)</p>
