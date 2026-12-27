---
title: "SDL_GetGamepadProduct(3)"
name: "sdl_getgamepadproduct"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadproduct/"
description: "SDL_GetGamepadProduct – Get the USB product ID of an opened gamepad, if available."
---

<p>SDL_GetGamepadProduct – Get the USB product ID of an opened gamepad, if available.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
Uint16 SDL_GetGamepadProduct(SDL_Gamepad *gamepad);</code></pre><h2>DESCRIPTION</h2>
<p>If the product ID isn't available this function returns 0.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>the gamepad object to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the USB product ID, or zero if unavailable.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGamepadProductForID</b>(3)</p>
