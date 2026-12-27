---
title: "SDL_HapticLeftRight(3)"
name: "sdl_hapticleftright"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hapticleftright/"
description: "SDL_HapticLeftRight – A structure containing a template for a Left/Right effect."
---

<p>SDL_HapticLeftRight – A structure containing a template for a Left/Right effect.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
typedef struct SDL_HapticLeftRight
{
    /* Header */
    SDL_HapticEffectType type;  /**&lt; SDL_HAPTIC_LEFTRIGHT */
    /* Replay */
    Uint32 length;          /**&lt; Duration of the effect in milliseconds. */
    /* Rumble */
    Uint16 large_magnitude; /**&lt; Control of the large controller motor. */
    Uint16 small_magnitude; /**&lt; Control of the small controller motor. */
} SDL_HapticLeftRight;</code></pre><h2>DESCRIPTION</h2>
<p>This struct is exclusively for the <b>SDL_HAPTIC_LEFTRIGHT</b> effect.</p>
<p>The Left/Right effect is used to explicitly control the large and small motors, commonly found in modern game controllers. The small (right) motor is high frequency, and the large (left) motor is low frequency.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HAPTIC_LEFTRIGHT</b>(3), <b>SDL_HapticEffect</b>(3type)</p>
