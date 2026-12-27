---
title: "SDL_GetJoystickName(3)"
name: "sdl_getjoystickname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickname/"
description: "SDL_GetJoystickName – Get the implementation dependent name of a joystick."
---

<p>SDL_GetJoystickName – Get the implementation dependent name of a joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
const char * SDL_GetJoystickName(SDL_Joystick *joystick);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>the <b>SDL_Joystick</b> obtained from <b>SDL_OpenJoystick</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the name of the selected joystick. If no name can be found, this function returns NULL; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetJoystickNameForID</b>(3)</p>
