---
title: "SDL_GetGamepadAppleSFSymbolsNameForAxis(3)"
name: "sdl_getgamepadapplesfsymbolsnameforaxis"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadapplesfsymbolsnameforaxis/"
description: "SDL_GetGamepadAppleSFSymbolsNameForAxis – Return the sfSymbolsName for a given axis on a gamepad on Apple platforms."
---

<p>SDL_GetGamepadAppleSFSymbolsNameForAxis – Return the sfSymbolsName for a given axis on a gamepad on Apple platforms.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
const char * SDL_GetGamepadAppleSFSymbolsNameForAxis(SDL_Gamepad *gamepad, SDL_GamepadAxis axis);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>the gamepad to query.</dd> 
<dt><i>axis</i></dt> 
<dd>an axis on the gamepad.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the sfSymbolsName or NULL if the name can't be found.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGamepadAppleSFSymbolsNameForButton</b>(3)</p>
