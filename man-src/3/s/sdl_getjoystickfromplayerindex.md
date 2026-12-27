---
title: "SDL_GetJoystickFromPlayerIndex(3)"
name: "sdl_getjoystickfromplayerindex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickfromplayerindex/"
description: "SDL_GetJoystickFromPlayerIndex – Get the SDL_Joystick associated with a player index."
---

<p>SDL_GetJoystickFromPlayerIndex – Get the <b>SDL_Joystick</b> associated with a player index.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
SDL_Joystick * SDL_GetJoystickFromPlayerIndex(int player_index);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>player_index</i></dt> 
<dd>the player index to get the <b>SDL_Joystick</b> for.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an <b>SDL_Joystick</b> on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetJoystickPlayerIndex</b>(3), <b>SDL_SetJoystickPlayerIndex</b>(3)</p>
