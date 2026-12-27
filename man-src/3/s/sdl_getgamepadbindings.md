---
title: "SDL_GetGamepadBindings(3)"
name: "sdl_getgamepadbindings"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadbindings/"
description: "SDL_GetGamepadBindings – Get the SDL joystick layer bindings for a gamepad."
---

<p>SDL_GetGamepadBindings – Get the SDL joystick layer bindings for a gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
SDL_GamepadBinding ** SDL_GetGamepadBindings(SDL_Gamepad *gamepad, int *count);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>a gamepad.</dd> 
<dt><i>count</i></dt> 
<dd>a pointer filled in with the number of bindings returned.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a NULL terminated array of pointers to bindings or NULL on failure; call <b>SDL_GetError</b>() for more information. This is a single allocation that should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
