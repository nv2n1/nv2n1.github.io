---
title: "SDL_GetJoystickGUID(3)"
name: "sdl_getjoystickguid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickguid/"
description: "SDL_GetJoystickGUID – Get the implementation-dependent GUID for the joystick."
---

<p>SDL_GetJoystickGUID – Get the implementation-dependent GUID for the joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
SDL_GUID SDL_GetJoystickGUID(SDL_Joystick *joystick);</code></pre><h2>DESCRIPTION</h2>
<p>This function requires an open joystick.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>the <b>SDL_Joystick</b> obtained from <b>SDL_OpenJoystick</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the GUID of the given joystick. If called on an invalid index, this function returns a zero GUID; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetJoystickGUIDForID</b>(3), <b>SDL_GUIDToString</b>(3)</p>
