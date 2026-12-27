---
title: "SDL_GetGamepadSteamHandle(3)"
name: "sdl_getgamepadsteamhandle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadsteamhandle/"
description: "SDL_GetGamepadSteamHandle – Get the Steam Input handle of an opened gamepad, if available."
---

<p>SDL_GetGamepadSteamHandle – Get the Steam Input handle of an opened gamepad, if available.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
Uint64 SDL_GetGamepadSteamHandle(SDL_Gamepad *gamepad);</code></pre><h2>DESCRIPTION</h2>
<p>Returns an InputHandle_t for the gamepad that can be used with Steam Input API: https://partner.steamgames.com/doc/api/ISteamInput</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>the gamepad object to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the gamepad handle, or 0 if unavailable.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
