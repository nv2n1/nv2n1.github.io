---
title: "SDL_GetGamepadPlayerIndex(3)"
name: "sdl_getgamepadplayerindex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadplayerindex/"
description: "SDL_GetGamepadPlayerIndex – Get the player index of an opened gamepad."
---

<p>SDL_GetGamepadPlayerIndex – Get the player index of an opened gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
int SDL_GetGamepadPlayerIndex(SDL_Gamepad *gamepad);</code></pre><h2>DESCRIPTION</h2>
<p>For XInput gamepads this returns the XInput user index.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>the gamepad object to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the player index for gamepad, or -1 if it's not available.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetGamepadPlayerIndex</b>(3)</p>
