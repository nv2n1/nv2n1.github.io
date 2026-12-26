---
title: "sdl_joybuttonevent(3)"
name: "sdl_joybuttonevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_joybuttonevent/"
description: "SDL_JoyButtonEvent – Joystick button event structure (event.jbutton.*)"
---

<p>SDL_JoyButtonEvent – Joystick button event structure (event.jbutton.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_JoyButtonEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_JOYSTICK_BUTTON_DOWN or SDL_EVENT_JOYSTICK_BUTTON_UP */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_JoystickID which; /**&lt; The joystick instance id */
    Uint8 button;       /**&lt; The joystick button index */
    bool down;      /**&lt; true if the button is pressed */
    Uint8 padding1;
    Uint8 padding2;
} SDL_JoyButtonEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
