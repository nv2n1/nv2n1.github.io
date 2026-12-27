---
title: "SDL_JoystickConnectionState(3)"
name: "sdl_joystickconnectionstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_joystickconnectionstate/"
description: "SDL_JoystickConnectionState – Possible connection states for a joystick device."
---

<p>SDL_JoystickConnectionState – Possible connection states for a joystick device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
typedef enum SDL_JoystickConnectionState
{
    SDL_JOYSTICK_CONNECTION_INVALID = -1,
    SDL_JOYSTICK_CONNECTION_UNKNOWN,
    SDL_JOYSTICK_CONNECTION_WIRED,
    SDL_JOYSTICK_CONNECTION_WIRELESS
} SDL_JoystickConnectionState;</code></pre><h2>DESCRIPTION</h2>
<p>This is used by <b>SDL_GetJoystickConnectionState</b> to report how a device is connected to the system.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
