---
title: "SDL_GetJoystickNameForID(3)"
name: "sdl_getjoysticknameforid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoysticknameforid/"
description: "SDL_GetJoystickNameForID – Get the implementation dependent name of a joystick."
---

<p>SDL_GetJoystickNameForID – Get the implementation dependent name of a joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
const char * SDL_GetJoystickNameForID(SDL_JoystickID instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>This can be called before any joysticks are opened.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the joystick instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the name of the selected joystick. If no name can be found, this function returns NULL; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetJoystickName</b>(3), <b>SDL_GetJoysticks</b>(3)</p>
