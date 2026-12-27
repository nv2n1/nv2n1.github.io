---
title: "SDL_SetJoystickPlayerIndex(3)"
name: "sdl_setjoystickplayerindex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setjoystickplayerindex/"
description: "SDL_SetJoystickPlayerIndex – Set the player index of an opened joystick."
---

<p>SDL_SetJoystickPlayerIndex – Set the player index of an opened joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
bool SDL_SetJoystickPlayerIndex(SDL_Joystick *joystick, int player_index);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>the <b>SDL_Joystick</b> obtained from <b>SDL_OpenJoystick</b>().  </dd> 
<dt><i>player_index</i></dt> 
<dd>player index to assign to this joystick, or -1 to clear the player index and turn off player LEDs.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetJoystickPlayerIndex</b>(3)</p>
