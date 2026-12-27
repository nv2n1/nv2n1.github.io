---
title: "SDL_SetGamepadPlayerIndex(3)"
name: "sdl_setgamepadplayerindex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setgamepadplayerindex/"
description: "SDL_SetGamepadPlayerIndex – Set the player index of an opened gamepad."
---

<p>SDL_SetGamepadPlayerIndex – Set the player index of an opened gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
bool SDL_SetGamepadPlayerIndex(SDL_Gamepad *gamepad, int player_index);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>the gamepad object to adjust.</dd> 
<dt><i>player_index</i></dt> 
<dd>player index to assign to this gamepad, or -1 to clear the player index and turn off player LEDs.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGamepadPlayerIndex</b>(3)</p>
