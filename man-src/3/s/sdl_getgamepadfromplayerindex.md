---
title: "SDL_GetGamepadFromPlayerIndex(3)"
name: "sdl_getgamepadfromplayerindex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadfromplayerindex/"
description: "SDL_GetGamepadFromPlayerIndex – Get the SDL_Gamepad associated with a player index."
---

<p>SDL_GetGamepadFromPlayerIndex – Get the <b>SDL_Gamepad</b> associated with a player index.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
SDL_Gamepad * SDL_GetGamepadFromPlayerIndex(int player_index);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>player_index</i></dt> 
<dd>the player index, which different from the instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the <b>SDL_Gamepad</b> associated with a player index.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGamepadPlayerIndex</b>(3), <b>SDL_SetGamepadPlayerIndex</b>(3)</p>
