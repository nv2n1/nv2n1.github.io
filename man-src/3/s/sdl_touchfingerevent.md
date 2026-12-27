---
title: "SDL_TouchFingerEvent(3)"
name: "sdl_touchfingerevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_touchfingerevent/"
description: "SDL_TouchFingerEvent – Touch finger event structure (event.tfinger.*)"
---

<p>SDL_TouchFingerEvent – Touch finger event structure (event.tfinger.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_TouchFingerEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_FINGER_DOWN, SDL_EVENT_FINGER_UP, SDL_EVENT_FINGER_MOTION, or SDL_EVENT_FINGER_CANCELED */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_TouchID touchID; /**&lt; The touch device id */
    SDL_FingerID fingerID;
    float x;            /**&lt; Normalized in the range 0...1 */
    float y;            /**&lt; Normalized in the range 0...1 */
    float dx;           /**&lt; Normalized in the range -1...1 */
    float dy;           /**&lt; Normalized in the range -1...1 */
    float pressure;     /**&lt; Normalized in the range 0...1 */
    SDL_WindowID windowID; /**&lt; The window underneath the finger, if any */
} SDL_TouchFingerEvent;</code></pre><h2>DESCRIPTION</h2>
<p>Coordinates in this event are normalized. <b>x</b> and <b>y</b> are normalized to a range between 0.0f and 1.0f, relative to the window, so (0,0) is the top left and (1,1) is the bottom right. Delta coordinates <b>dx</b> and <b>dy</b> are normalized in the ranges of -1.0f (traversed all the way from the bottom or right to all the way up or left) to 1.0f (traversed all the way from the top or left to all the way down or right).</p>
<p>Note that while the coordinates are _normalized_, they are not _clamped_, which means in some circumstances you can get a value outside of this range. For example, a renderer using logical presentation might give a negative value when the touch is in the letterboxing. Some platforms might report a touch outside of the window, which will also be outside of the range.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
