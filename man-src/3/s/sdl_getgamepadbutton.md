---
title: "SDL_GetGamepadButton(3)"
name: "sdl_getgamepadbutton"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadbutton/"
description: "SDL_GetGamepadButton – Get the current state of a button on a gamepad."
---

<p>SDL_GetGamepadButton – Get the current state of a button on a gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
bool SDL_GetGamepadButton(SDL_Gamepad *gamepad, SDL_GamepadButton button);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>a gamepad.</dd> 
<dt><i>button</i></dt> 
<dd>a button index (one of the <b>SDL_GamepadButton</b> values).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the button is pressed, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GamepadHasButton</b>(3), <b>SDL_GetGamepadAxis</b>(3)</p>
