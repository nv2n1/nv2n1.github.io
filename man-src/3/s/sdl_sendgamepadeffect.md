---
title: "SDL_SendGamepadEffect(3)"
name: "sdl_sendgamepadeffect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_sendgamepadeffect/"
description: "SDL_SendGamepadEffect – Send a gamepad specific effect packet."
---

<p>SDL_SendGamepadEffect – Send a gamepad specific effect packet.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
bool SDL_SendGamepadEffect(SDL_Gamepad *gamepad, const void *data, int size);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>the gamepad to affect.</dd> 
<dt><i>data</i></dt> 
<dd>the data to send to the gamepad.</dd> 
<dt><i>size</i></dt> 
<dd>the size of the data to send to the gamepad.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
