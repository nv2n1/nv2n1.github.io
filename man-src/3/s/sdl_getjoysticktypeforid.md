---
title: "SDL_GetJoystickTypeForID(3)"
name: "sdl_getjoysticktypeforid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoysticktypeforid/"
description: "SDL_GetJoystickTypeForID – Get the type of a joystick, if available."
---

<p>SDL_GetJoystickTypeForID – Get the type of a joystick, if available.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
SDL_JoystickType SDL_GetJoystickTypeForID(SDL_JoystickID instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>This can be called before any joysticks are opened.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the joystick instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the <b>SDL_JoystickType</b> of the selected joystick. If called with an invalid instance_id, this function returns <b>SDL_JOYSTICK_TYPE_UNKNOWN</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetJoystickType</b>(3), <b>SDL_GetJoysticks</b>(3)</p>
