---
title: "SDL_HapticCondition(3)"
name: "sdl_hapticcondition"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hapticcondition/"
description: "SDL_HapticCondition – A structure containing a template for a Condition effect."
---

<p>SDL_HapticCondition – A structure containing a template for a Condition effect.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
typedef struct SDL_HapticCondition
{
    /* Header */
    SDL_HapticEffectType type;      /**&lt; SDL_HAPTIC_SPRING, SDL_HAPTIC_DAMPER,
                                         SDL_HAPTIC_INERTIA or SDL_HAPTIC_FRICTION */
    SDL_HapticDirection direction;  /**&lt; Direction of the effect. */
    /* Replay */
    Uint32 length;          /**&lt; Duration of the effect. */
    Uint16 delay;           /**&lt; Delay before starting the effect. */
    /* Trigger */
    Uint16 button;          /**&lt; Button that triggers the effect. */
    Uint16 interval;        /**&lt; How soon it can be triggered again after button. */
    /* Condition */
    Uint16 right_sat[3];    /**&lt; Level when joystick is to the positive side; max 0xFFFF. */
    Uint16 left_sat[3];     /**&lt; Level when joystick is to the negative side; max 0xFFFF. */
    Sint16 right_coeff[3];  /**&lt; How fast to increase the force towards the positive side. */
    Sint16 left_coeff[3];   /**&lt; How fast to increase the force towards the negative side. */
    Uint16 deadband[3];     /**&lt; Size of the dead zone; max 0xFFFF: whole axis-range when 0-centered. */
    Sint16 center[3];       /**&lt; Position of the dead zone. */
} SDL_HapticCondition;</code></pre><h2>DESCRIPTION</h2>
<p>The struct handles the following effects:</p>
<p>• <b>SDL_HAPTIC_SPRING</b>: Effect based on axes position.</p>
<p>• <b>SDL_HAPTIC_DAMPER</b>: Effect based on axes velocity.</p>
<p>• <b>SDL_HAPTIC_INERTIA</b>: Effect based on axes acceleration.</p>
<p>• <b>SDL_HAPTIC_FRICTION</b>: Effect based on axes movement.</p>
<p>Direction is handled by condition internals instead of a direction member. The condition effect specific members have three parameters. The first refers to the X axis, the second refers to the Y axis and the third refers to the Z axis. The right terms refer to the positive side of the axis and the left terms refer to the negative side of the axis. Please refer to the <b>SDL_HapticDirection</b> diagram for which side is positive and which is negative.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HapticDirection</b>(3type), <b>SDL_HAPTIC_SPRING</b>(3), <b>SDL_HAPTIC_DAMPER</b>(3), <b>SDL_HAPTIC_INERTIA</b>(3), <b>SDL_HAPTIC_FRICTION</b>(3), <b>SDL_HapticEffect</b>(3type)</p>
