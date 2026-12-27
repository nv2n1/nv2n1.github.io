---
title: "SDL_HapticCustom(3)"
name: "sdl_hapticcustom"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hapticcustom/"
description: "SDL_HapticCustom – A structure containing a template for the SDL_HAPTIC_CUSTOM effect."
---

<p>SDL_HapticCustom – A structure containing a template for the <b>SDL_HAPTIC_CUSTOM</b> effect.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
typedef struct SDL_HapticCustom
{
    /* Header */
    SDL_HapticEffectType type;      /**&lt; SDL_HAPTIC_CUSTOM */
    SDL_HapticDirection direction;  /**&lt; Direction of the effect. */
    /* Replay */
    Uint32 length;          /**&lt; Duration of the effect. */
    Uint16 delay;           /**&lt; Delay before starting the effect. */
    /* Trigger */
    Uint16 button;          /**&lt; Button that triggers the effect. */
    Uint16 interval;        /**&lt; How soon it can be triggered again after button. */
    /* Custom */
    Uint8 channels;         /**&lt; Axes to use, minimum of one. */
    Uint16 period;          /**&lt; Sample periods. */
    Uint16 samples;         /**&lt; Amount of samples. */
    Uint16 *data;           /**&lt; Should contain channels*samples items. */
    /* Envelope */
    Uint16 attack_length;   /**&lt; Duration of the attack. */
    Uint16 attack_level;    /**&lt; Level at the start of the attack. */
    Uint16 fade_length;     /**&lt; Duration of the fade. */
    Uint16 fade_level;      /**&lt; Level at the end of the fade. */
} SDL_HapticCustom;</code></pre><h2>DESCRIPTION</h2>
<p>This struct is exclusively for the <b>SDL_HAPTIC_CUSTOM</b> effect.</p>
<p>A custom force feedback effect is much like a periodic effect, where the application can define its exact shape. You will have to allocate the data yourself. Data should consist of channels * samples <b>Uint16</b> samples.</p>
<p>If channels is one, the effect is rotated using the defined direction. Otherwise it uses the samples in data for the different axes.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HAPTIC_CUSTOM</b>(3), <b>SDL_HapticEffect</b>(3type)</p>
