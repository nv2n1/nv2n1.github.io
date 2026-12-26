---
title: "sdl_joyhatevent(3)"
name: "sdl_joyhatevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_joyhatevent/"
description: "SDL_JoyHatEvent – Joystick hat position change event structure (event.jhat.*)"
---

<p>SDL_JoyHatEvent – Joystick hat position change event structure (event.jhat.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_JoyHatEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_JOYSTICK_HAT_MOTION */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_JoystickID which; /**&lt; The joystick instance id */
    Uint8 hat;          /**&lt; The joystick hat index */
    Uint8 value;        /**&lt; The hat position value.
                         *   \sa SDL_HAT_LEFTUP SDL_HAT_UP SDL_HAT_RIGHTUP
                         *   \sa SDL_HAT_LEFT SDL_HAT_CENTERED SDL_HAT_RIGHT
                         *   \sa SDL_HAT_LEFTDOWN SDL_HAT_DOWN SDL_HAT_RIGHTDOWN
                         *
                         *   Note that zero means the POV is centered.
                         */
    Uint8 padding1;
    Uint8 padding2;
} SDL_JoyHatEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
