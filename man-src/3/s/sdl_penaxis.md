---
title: "SDL_PenAxis(3)"
name: "sdl_penaxis"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_penaxis/"
description: "SDL_PenAxis – Pen axis indices."
---

<p>SDL_PenAxis – Pen axis indices.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pen.h&gt;
typedef enum SDL_PenAxis
{
    SDL_PEN_AXIS_PRESSURE,  /**&lt; Pen pressure.  Unidirectional: 0 to 1.0 */
    SDL_PEN_AXIS_XTILT,     /**&lt; Pen horizontal tilt angle.  Bidirectional: -90.0 to 90.0 (left-to-right). */
    SDL_PEN_AXIS_YTILT,     /**&lt; Pen vertical tilt angle.  Bidirectional: -90.0 to 90.0 (top-to-down). */
    SDL_PEN_AXIS_DISTANCE,  /**&lt; Pen distance to drawing surface.  Unidirectional: 0.0 to 1.0 */
    SDL_PEN_AXIS_ROTATION,  /**&lt; Pen barrel rotation.  Bidirectional: -180 to 179.9 (clockwise, 0 is facing up, -180.0 is facing down). */
    SDL_PEN_AXIS_SLIDER,    /**&lt; Pen finger wheel or slider (e.g., Airbrush Pen).  Unidirectional: 0 to 1.0 */
    SDL_PEN_AXIS_TANGENTIAL_PRESSURE,    /**&lt; Pressure from squeezing the pen ("barrel pressure"). */
    SDL_PEN_AXIS_COUNT       /**&lt; Total known pen axis types in this version of SDL. This number may grow in future releases! */
} SDL_PenAxis;</code></pre><h2>DESCRIPTION</h2>
<p>These are the valid values for the <b>axis</b> field in <b>SDL_PenAxisEvent</b>. All axes are either normalised to 0..1 or report a (positive or negative) angle in degrees, with 0.0 representing the centre. Not all pens/backends support all axes: unsupported axes are always zero.</p>
<p>To convert angles for tilt and rotation into vector representation, use <b>SDL_sinf</b> on the XTILT, YTILT, or ROTATION component, for example:</p>
<p><b>SDL_sinf(xtilt * SDL_PI_F / 180.0)</b>.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
