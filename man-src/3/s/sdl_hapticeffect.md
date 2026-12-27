---
title: "SDL_HapticEffect(3)"
name: "sdl_hapticeffect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hapticeffect/"
description: "SDL_HapticEffect – The generic template for any haptic effect."
---

<p>SDL_HapticEffect – The generic template for any haptic effect.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
typedef union SDL_HapticEffect
{
    /* Common for all force feedback effects */
    SDL_HapticEffectType type;      /**&lt; Effect type. */
    SDL_HapticConstant constant;    /**&lt; Constant effect. */
    SDL_HapticPeriodic periodic;    /**&lt; Periodic effect. */
    SDL_HapticCondition condition;  /**&lt; Condition effect. */
    SDL_HapticRamp ramp;            /**&lt; Ramp effect. */
    SDL_HapticLeftRight leftright;  /**&lt; Left/Right effect. */
    SDL_HapticCustom custom;        /**&lt; Custom effect. */
} SDL_HapticEffect;</code></pre><h2>DESCRIPTION</h2>
<p>All values max at 32767 (0x7FFF). Signed values also can be negative. Time values unless specified otherwise are in milliseconds.</p>
<p>You can also pass <b>SDL_HAPTIC_INFINITY</b> to length instead of a 0-32767 value. Neither delay, interval, attack_length nor fade_length support <b>SDL_HAPTIC_INFINITY</b>. Fade will also not be used since effect never ends.</p>
<p>Additionally, the <b>SDL_HAPTIC_RAMP</b> effect does not support a duration of <b>SDL_HAPTIC_INFINITY</b>.</p>
<p>Button triggers may not be supported on all devices, it is advised to not use them if possible. Buttons start at index 1 instead of index 0 like the joystick.</p>
<p>If both attack_length and fade_level are 0, the envelope is not used, otherwise both values are used.</p>
<p>Common parts:</p>

<dl> 
 
<dd> <pre> // Replay - All effects have this
 Uint32 length;        // Duration of effect (ms).
 Uint16 delay;         // Delay before starting effect.
 // Trigger - All effects have this
 Uint16 button;        // Button that triggers effect.
 Uint16 interval;      // How soon before effect can be triggered again.
 // Envelope - All effects except condition effects have this
 Uint16 attack_length; // Duration of the attack (ms).
 Uint16 attack_level;  // Level at the start of the attack.
 Uint16 fade_length;   // Duration of the fade out (ms).
 Uint16 fade_level;    // Level at the end of the fade.
    </pre> </dd>
</dl>
<p>Here we have an example of a constant effect evolution in time:</p>

<dl> 
 
<dd> <pre> Strength
 ^
 |
 |    effect level --&gt;  _________________
 |                     /                 \
 |                    /                   \
 |                   /                     \
 |                  /                       \
 | attack_level --&gt; |                        \
 |                  |                        |  &lt;---  fade_level
 |
 +--------------------------------------------------&gt; Time
                    [--]                 [---]
                    attack_length        fade_length
 [------------------][-----------------------]
 delay               length
    </pre> </dd>
</dl>
<p>Note either the attack_level or the fade_level may be above the actual effect level.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HapticConstant</b>(3type), <b>SDL_HapticPeriodic</b>(3type), <b>SDL_HapticCondition</b>(3type), <b>SDL_HapticRamp</b>(3type), <b>SDL_HapticLeftRight</b>(3type), <b>SDL_HapticCustom</b>(3type)</p>
