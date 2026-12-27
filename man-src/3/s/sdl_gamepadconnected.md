---
title: "SDL_GamepadConnected(3)"
name: "sdl_gamepadconnected"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gamepadconnected/"
description: "SDL_GamepadConnected – Check if a gamepad has been opened and is currently connected."
---

<p>SDL_GamepadConnected – Check if a gamepad has been opened and is currently connected.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
bool SDL_GamepadConnected(SDL_Gamepad *gamepad);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>a gamepad identifier previously returned by <b>SDL_OpenGamepad</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the gamepad has been opened and is currently connected, or false if not.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
