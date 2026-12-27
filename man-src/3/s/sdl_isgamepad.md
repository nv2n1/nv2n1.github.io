---
title: "SDL_IsGamepad(3)"
name: "sdl_isgamepad"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_isgamepad/"
description: "SDL_IsGamepad – Check if the given joystick is supported by the gamepad interface."
---

<p>SDL_IsGamepad – Check if the given joystick is supported by the gamepad interface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
bool SDL_IsGamepad(SDL_JoystickID instance_id);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the joystick instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the given joystick is supported by the gamepad interface, false if it isn't or it's an invalid index.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetJoysticks</b>(3), <b>SDL_OpenGamepad</b>(3)</p>
