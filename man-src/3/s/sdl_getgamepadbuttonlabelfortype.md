---
title: "SDL_GetGamepadButtonLabelForType(3)"
name: "sdl_getgamepadbuttonlabelfortype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadbuttonlabelfortype/"
description: "SDL_GetGamepadButtonLabelForType – Get the label of a button on a gamepad."
---

<p>SDL_GetGamepadButtonLabelForType – Get the label of a button on a gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
SDL_GamepadButtonLabel SDL_GetGamepadButtonLabelForType(SDL_GamepadType type, SDL_GamepadButton button);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>type</i></dt> 
<dd>the type of gamepad to check.</dd> 
<dt><i>button</i></dt> 
<dd>a button index (one of the <b>SDL_GamepadButton</b> values).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the <b>SDL_GamepadButtonLabel</b> enum corresponding to the button label.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGamepadButtonLabel</b>(3)</p>
