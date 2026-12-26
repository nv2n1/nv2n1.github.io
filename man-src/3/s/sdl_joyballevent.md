---
title: "sdl_joyballevent(3)"
name: "sdl_joyballevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_joyballevent/"
description: "SDL_JoyBallEvent – Joystick trackball motion event structure (event.jball.*)"
---

<p>SDL_JoyBallEvent – Joystick trackball motion event structure (event.jball.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_JoyBallEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_JOYSTICK_BALL_MOTION */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_JoystickID which; /**&lt; The joystick instance id */
    Uint8 ball;         /**&lt; The joystick trackball index */
    Uint8 padding1;
    Uint8 padding2;
    Uint8 padding3;
    Sint16 xrel;        /**&lt; The relative motion in the X direction */
    Sint16 yrel;        /**&lt; The relative motion in the Y direction */
} SDL_JoyBallEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
