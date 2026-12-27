---
title: "SDL_GamepadButtonEvent(3)"
name: "sdl_gamepadbuttonevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gamepadbuttonevent/"
description: "SDL_GamepadButtonEvent – Gamepad button event structure (event.gbutton.*)"
---

<p>SDL_GamepadButtonEvent – Gamepad button event structure (event.gbutton.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_GamepadButtonEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_GAMEPAD_BUTTON_DOWN or SDL_EVENT_GAMEPAD_BUTTON_UP */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_JoystickID which; /**&lt; The joystick instance id */
    Uint8 button;       /**&lt; The gamepad button (SDL_GamepadButton) */
    bool down;      /**&lt; true if the button is pressed */
    Uint8 padding1;
    Uint8 padding2;
} SDL_GamepadButtonEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
