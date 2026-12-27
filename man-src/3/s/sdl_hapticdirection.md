---
title: "SDL_HapticDirection(3)"
name: "sdl_hapticdirection"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hapticdirection/"
description: "SDL_HapticDirection – Structure that represents a haptic direction."
---

<p>SDL_HapticDirection – Structure that represents a haptic direction.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
typedef struct SDL_HapticDirection
{
    SDL_HapticDirectionType type;  /**&lt; The type of encoding. */
    Sint32 dir[3];                 /**&lt; The encoded direction. */
} SDL_HapticDirection;</code></pre><h2>DESCRIPTION</h2>
<p>This is the direction where the force comes from, instead of the direction in which the force is exerted.</p>
<p>Directions can be specified by:</p>
<p>• <b>SDL_HAPTIC_POLAR</b> : Specified by polar coordinates.</p>
<p>• <b>SDL_HAPTIC_CARTESIAN</b> : Specified by cartesian coordinates.</p>
<p>• <b>SDL_HAPTIC_SPHERICAL</b> : Specified by spherical coordinates.</p>
<p>Cardinal directions of the haptic device are relative to the positioning of the device. North is considered to be away from the user.</p>
<p>The following diagram represents the cardinal directions:</p>

<dl> 
 
<dd> <pre>               .--.
               |__| .-------.
               |=.| |.-----.|
               |--| ||     ||
               |  | |'-----'|
               |__|~')_____('
                 [ COMPUTER ]
                   North (0,-1)
                       ^
                       |
                       |
 (-1,0)  West &lt;----[ HAPTIC ]----&gt; East (1,0)
                       |
                       |
                       v
                    South (0,1)
                    [ USER ]
                      \|||/
                      (o o)
                ---ooO-(_)-Ooo---
    </pre> </dd>
</dl>
<p>If type is <b>SDL_HAPTIC_POLAR</b>, direction is encoded by hundredths of a degree starting north and turning clockwise. <b>SDL_HAPTIC_POLAR</b> only uses the first <b>dir</b> parameter. The cardinal directions would be:</p>
<p>• North: 0 (0 degrees)</p>
<p>• East: 9000 (90 degrees)</p>
<p>• South: 18000 (180 degrees)</p>
<p>• West: 27000 (270 degrees)</p>
<p>If type is <b>SDL_HAPTIC_CARTESIAN</b>, direction is encoded by three positions (X axis, Y axis and Z axis (with 3 axes)). <b>SDL_HAPTIC_CARTESIAN</b> uses the first three <b>dir</b> parameters. The cardinal directions would be:</p>
<p>• North: 0,-1, 0</p>
<p>• East: 1, 0, 0</p>
<p>• South: 0, 1, 0</p>
<p>• West: -1, 0, 0</p>
<p>The Z axis represents the height of the effect if supported, otherwise it's unused. In cartesian encoding (1, 2) would be the same as (2, 4), you can use any multiple you want, only the direction matters.</p>
<p>If type is <b>SDL_HAPTIC_SPHERICAL</b>, direction is encoded by two rotations. The first two <b>dir</b> parameters are used. The <b>dir</b> parameters are as follows (all values are in hundredths of degrees):</p>
<p>• Degrees from (1, 0) rotated towards (0, 1).</p>
<p>• Degrees towards (0, 0, 1) (device needs at least 3 axes).</p>
<p>Example of force coming from the south with all encodings (force coming from the south means the user will have to pull the stick to counteract):</p>

<dl> 
 
<dd> <pre> SDL_HapticDirection direction;
 // Cartesian directions
 direction.type = SDL_HAPTIC_CARTESIAN; // Using cartesian direction encoding.
 direction.dir[0] = 0; // X position
 direction.dir[1] = 1; // Y position
 // Assuming the device has 2 axes, we don't need to specify third parameter.
 // Polar directions
 direction.type = SDL_HAPTIC_POLAR; // We'll be using polar direction encoding.
 direction.dir[0] = 18000; // Polar only uses first parameter
 // Spherical coordinates
 direction.type = SDL_HAPTIC_SPHERICAL; // Spherical encoding
 direction.dir[0] = 9000; // Since we only have two axes we don't need more parameters.
    </pre> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HAPTIC_POLAR</b>(3), <b>SDL_HAPTIC_CARTESIAN</b>(3), <b>SDL_HAPTIC_SPHERICAL</b>(3), <b>SDL_HAPTIC_STEERING_AXIS</b>(3), <b>SDL_HapticEffect</b>(3type), <b>SDL_GetNumHapticAxes</b>(3)</p>
