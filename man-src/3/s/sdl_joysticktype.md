---
title: "SDL_JoystickType(3)"
name: "sdl_joysticktype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_joysticktype/"
description: "SDL_JoystickType – An enum of some common joystick types."
---

<p>SDL_JoystickType – An enum of some common joystick types.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
typedef enum SDL_JoystickType
{
    SDL_JOYSTICK_TYPE_UNKNOWN,
    SDL_JOYSTICK_TYPE_GAMEPAD,
    SDL_JOYSTICK_TYPE_WHEEL,
    SDL_JOYSTICK_TYPE_ARCADE_STICK,
    SDL_JOYSTICK_TYPE_FLIGHT_STICK,
    SDL_JOYSTICK_TYPE_DANCE_PAD,
    SDL_JOYSTICK_TYPE_GUITAR,
    SDL_JOYSTICK_TYPE_DRUM_KIT,
    SDL_JOYSTICK_TYPE_ARCADE_PAD,
    SDL_JOYSTICK_TYPE_THROTTLE,
    SDL_JOYSTICK_TYPE_COUNT
} SDL_JoystickType;</code></pre><h2>DESCRIPTION</h2>
<p>In some cases, SDL can identify a low-level joystick as being a certain type of device, and will report it through <b>SDL_GetJoystickType</b> (or <b>SDL_GetJoystickTypeForID</b>).</p>
<p>This is by no means a complete list of everything that can be plugged into a computer.</p>
<p>You may refer to <br/> ⟨URL: ⟩ table for a general understanding of each joystick type.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
