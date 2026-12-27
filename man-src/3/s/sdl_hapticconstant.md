---
title: "SDL_HapticConstant(3)"
name: "sdl_hapticconstant"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hapticconstant/"
description: "SDL_HapticConstant – A structure containing a template for a Constant effect."
---

<p>SDL_HapticConstant – A structure containing a template for a Constant effect.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
typedef struct SDL_HapticConstant
{
    /* Header */
    SDL_HapticEffectType type;      /**&lt; SDL_HAPTIC_CONSTANT */
    SDL_HapticDirection direction;  /**&lt; Direction of the effect. */
    /* Replay */
    Uint32 length;          /**&lt; Duration of the effect. */
    Uint16 delay;           /**&lt; Delay before starting the effect. */
    /* Trigger */
    Uint16 button;          /**&lt; Button that triggers the effect. */
    Uint16 interval;        /**&lt; How soon it can be triggered again after button. */
    /* Constant */
    Sint16 level;           /**&lt; Strength of the constant effect. */
    /* Envelope */
    Uint16 attack_length;   /**&lt; Duration of the attack. */
    Uint16 attack_level;    /**&lt; Level at the start of the attack. */
    Uint16 fade_length;     /**&lt; Duration of the fade. */
    Uint16 fade_level;      /**&lt; Level at the end of the fade. */
} SDL_HapticConstant;</code></pre><h2>DESCRIPTION</h2>
<p>This struct is exclusively for the <b>SDL_HAPTIC_CONSTANT</b> effect.</p>
<p>A constant effect applies a constant force in the specified direction to the joystick.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HAPTIC_CONSTANT</b>(3), <b>SDL_HapticEffect</b>(3type)</p>
