---
title: "SDL_GetGamepadButtonLabel(3)"
name: "sdl_getgamepadbuttonlabel"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadbuttonlabel/"
description: "SDL_GetGamepadButtonLabel – Get the label of a button on a gamepad."
---

<p>SDL_GetGamepadButtonLabel – Get the label of a button on a gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
SDL_GamepadButtonLabel SDL_GetGamepadButtonLabel(SDL_Gamepad *gamepad, SDL_GamepadButton button);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>a gamepad.</dd> 
<dt><i>button</i></dt> 
<dd>a button index (one of the <b>SDL_GamepadButton</b> values).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the <b>SDL_GamepadButtonLabel</b> enum corresponding to the button label.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGamepadButtonLabelForType</b>(3)</p>
