---
title: "SDL_GamepadHasButton(3)"
name: "sdl_gamepadhasbutton"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gamepadhasbutton/"
description: "SDL_GamepadHasButton – Query whether a gamepad has a given button."
---

<p>SDL_GamepadHasButton – Query whether a gamepad has a given button.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
bool SDL_GamepadHasButton(SDL_Gamepad *gamepad, SDL_GamepadButton button);</code></pre><h2>DESCRIPTION</h2>
<p>This merely reports whether the gamepad's mapping defined this button, as that is all the information SDL has about the physical device.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>a gamepad.</dd> 
<dt><i>button</i></dt> 
<dd>a button enum value (an <b>SDL_GamepadButton</b> value).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the gamepad has this button, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GamepadHasAxis</b>(3)</p>
