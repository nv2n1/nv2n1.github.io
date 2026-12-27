---
title: "SDL_GetGamepadType(3)"
name: "sdl_getgamepadtype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadtype/"
description: "SDL_GetGamepadType – Get the type of an opened gamepad."
---

<p>SDL_GetGamepadType – Get the type of an opened gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
SDL_GamepadType SDL_GetGamepadType(SDL_Gamepad *gamepad);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>the gamepad object to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the gamepad type, or <b>SDL_GAMEPAD_TYPE_UNKNOWN</b> if it's not available.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGamepadTypeForID</b>(3)</p>
