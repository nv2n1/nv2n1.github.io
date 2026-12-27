---
title: "SDL_GetRealGamepadTypeForID(3)"
name: "sdl_getrealgamepadtypeforid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrealgamepadtypeforid/"
description: "SDL_GetRealGamepadTypeForID – Get the type of a gamepad, ignoring any mapping override."
---

<p>SDL_GetRealGamepadTypeForID – Get the type of a gamepad, ignoring any mapping override.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
SDL_GamepadType SDL_GetRealGamepadTypeForID(SDL_JoystickID instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>This can be called before any gamepads are opened.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the joystick instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the gamepad type.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGamepadTypeForID</b>(3), <b>SDL_GetGamepads</b>(3), <b>SDL_GetRealGamepadType</b>(3)</p>
