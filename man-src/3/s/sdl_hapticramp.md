---
title: "SDL_HapticRamp(3)"
name: "sdl_hapticramp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hapticramp/"
description: "SDL_HapticRamp – A structure containing a template for a Ramp effect."
---

<p>SDL_HapticRamp – A structure containing a template for a Ramp effect.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
typedef struct SDL_HapticRamp
{
    /* Header */
    SDL_HapticEffectType type;      /**&lt; SDL_HAPTIC_RAMP */
    SDL_HapticDirection direction;  /**&lt; Direction of the effect. */
    /* Replay */
    Uint32 length;          /**&lt; Duration of the effect. */
    Uint16 delay;           /**&lt; Delay before starting the effect. */
    /* Trigger */
    Uint16 button;          /**&lt; Button that triggers the effect. */
    Uint16 interval;        /**&lt; How soon it can be triggered again after button. */
    /* Ramp */
    Sint16 start;           /**&lt; Beginning strength level. */
    Sint16 end;             /**&lt; Ending strength level. */
    /* Envelope */
    Uint16 attack_length;   /**&lt; Duration of the attack. */
    Uint16 attack_level;    /**&lt; Level at the start of the attack. */
    Uint16 fade_length;     /**&lt; Duration of the fade. */
    Uint16 fade_level;      /**&lt; Level at the end of the fade. */
} SDL_HapticRamp;</code></pre><h2>DESCRIPTION</h2>
<p>This struct is exclusively for the <b>SDL_HAPTIC_RAMP</b> effect.</p>
<p>The ramp effect starts at start strength and ends at end strength. It augments in linear fashion. If you use attack and fade with a ramp the effects get added to the ramp effect making the effect become quadratic instead of linear.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HAPTIC_RAMP</b>(3), <b>SDL_HapticEffect</b>(3type)</p>
