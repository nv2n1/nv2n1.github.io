---
title: "SDL_GamepadTouchpadEvent(3)"
name: "sdl_gamepadtouchpadevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gamepadtouchpadevent/"
description: "SDL_GamepadTouchpadEvent – Gamepad touchpad event structure (event.gtouchpad.*)"
---

<p>SDL_GamepadTouchpadEvent – Gamepad touchpad event structure (event.gtouchpad.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_GamepadTouchpadEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_GAMEPAD_TOUCHPAD_DOWN or SDL_EVENT_GAMEPAD_TOUCHPAD_MOTION or SDL_EVENT_GAMEPAD_TOUCHPAD_UP */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_JoystickID which; /**&lt; The joystick instance id */
    Sint32 touchpad;    /**&lt; The index of the touchpad */
    Sint32 finger;      /**&lt; The index of the finger on the touchpad */
    float x;            /**&lt; Normalized in the range 0...1 with 0 being on the left */
    float y;            /**&lt; Normalized in the range 0...1 with 0 being at the top */
    float pressure;     /**&lt; Normalized in the range 0...1 */
} SDL_GamepadTouchpadEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
