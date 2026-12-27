---
title: "SDL_HapticPeriodic(3)"
name: "sdl_hapticperiodic"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hapticperiodic/"
description: "SDL_HapticPeriodic – A structure containing a template for a Periodic effect."
---

<p>SDL_HapticPeriodic – A structure containing a template for a Periodic effect.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
typedef struct SDL_HapticPeriodic
{
    /* Header */
    SDL_HapticEffectType type;      /**&lt; SDL_HAPTIC_SINE, SDL_HAPTIC_SQUARE
                                         SDL_HAPTIC_TRIANGLE, SDL_HAPTIC_SAWTOOTHUP or
                                         SDL_HAPTIC_SAWTOOTHDOWN */
    SDL_HapticDirection direction;  /**&lt; Direction of the effect. */
    /* Replay */
    Uint32 length;      /**&lt; Duration of the effect. */
    Uint16 delay;       /**&lt; Delay before starting the effect. */
    /* Trigger */
    Uint16 button;      /**&lt; Button that triggers the effect. */
    Uint16 interval;    /**&lt; How soon it can be triggered again after button. */
    /* Periodic */
    Uint16 period;      /**&lt; Period of the wave. */
    Sint16 magnitude;   /**&lt; Peak value; if negative, equivalent to 180 degrees extra phase shift. */
    Sint16 offset;      /**&lt; Mean value of the wave. */
    Uint16 phase;       /**&lt; Positive phase shift given by hundredth of a degree. */
    /* Envelope */
    Uint16 attack_length;   /**&lt; Duration of the attack. */
    Uint16 attack_level;    /**&lt; Level at the start of the attack. */
    Uint16 fade_length; /**&lt; Duration of the fade. */
    Uint16 fade_level;  /**&lt; Level at the end of the fade. */
} SDL_HapticPeriodic;</code></pre><h2>DESCRIPTION</h2>
<p>The struct handles the following effects:</p>
<p>• <b>SDL_HAPTIC_SINE</b></p>
<p>• <b>SDL_HAPTIC_SQUARE</b></p>
<p>• <b>SDL_HAPTIC_TRIANGLE</b></p>
<p>• <b>SDL_HAPTIC_SAWTOOTHUP</b></p>
<p>• <b>SDL_HAPTIC_SAWTOOTHDOWN</b></p>
<p>A periodic effect consists in a wave-shaped effect that repeats itself over time. The type determines the shape of the wave and the parameters determine the dimensions of the wave.</p>
<p>Phase is given by hundredth of a degree meaning that giving the phase a value of 9000 will displace it 25% of its period. Here are sample values:</p>
<p>• 0: No phase displacement.</p>
<p>• 9000: Displaced 25% of its period.</p>
<p>• 18000: Displaced 50% of its period.</p>
<p>• 27000: Displaced 75% of its period.</p>
<p>• 36000: Displaced 100% of its period, same as 0, but 0 is preferred.</p>
<p>Examples:</p>

<dl> 
 
<dd> <pre>  SDL_HAPTIC_SINE
    __      __      __      __
   /  \    /  \    /  \    /
  /    \__/    \__/    \__/
  SDL_HAPTIC_SQUARE
   __    __    __    __    __
  |  |  |  |  |  |  |  |  |  |
  |  |__|  |__|  |__|  |__|  |
  SDL_HAPTIC_TRIANGLE
    /\    /\    /\    /\    /\
   /  \  /  \  /  \  /  \  /
  /    \/    \/    \/    \/
  SDL_HAPTIC_SAWTOOTHUP
    /|  /|  /|  /|  /|  /|  /|
   / | / | / | / | / | / | / |
  /  |/  |/  |/  |/  |/  |/  |
  SDL_HAPTIC_SAWTOOTHDOWN
  \  |\  |\  |\  |\  |\  |\  |
   \ | \ | \ | \ | \ | \ | \ |
    \|  \|  \|  \|  \|  \|  \|
    </pre> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HAPTIC_SINE</b>(3), <b>SDL_HAPTIC_SQUARE</b>(3), <b>SDL_HAPTIC_TRIANGLE</b>(3), <b>SDL_HAPTIC_SAWTOOTHUP</b>(3), <b>SDL_HAPTIC_SAWTOOTHDOWN</b>(3), <b>SDL_HapticEffect</b>(3type)</p>
