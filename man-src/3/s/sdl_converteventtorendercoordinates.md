---
title: "SDL_ConvertEventToRenderCoordinates(3)"
name: "sdl_converteventtorendercoordinates"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_converteventtorendercoordinates/"
description: "SDL_ConvertEventToRenderCoordinates – Convert the coordinates in an event to render coordinates."
---

<p>SDL_ConvertEventToRenderCoordinates – Convert the coordinates in an event to render coordinates.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_ConvertEventToRenderCoordinates(SDL_Renderer *renderer, SDL_Event *event);</code></pre><h2>DESCRIPTION</h2>
<p>This takes into account several states:</p>
<p>• The window dimensions.</p>
<p>• The logical presentation settings <b></b>(<b>SDL_SetRenderLogicalPresentation</b>)</p>
<p>• The scale <b></b>(<b>SDL_SetRenderScale</b>)</p>
<p>• The viewport <b></b>(<b>SDL_SetRenderViewport</b>)</p>
<p>Various event types are converted with this function: mouse, touch, pen, etc.</p>
<p>Touch coordinates are converted from normalized coordinates in the window to non-normalized rendering coordinates.</p>
<p>Relative mouse coordinates (xrel and yrel event fields) are _also_ converted. Applications that do not want these fields converted should use <b>SDL_RenderCoordinatesFromWindow</b>() on the specific event fields instead of converting the entire event structure.</p>
<p>Once converted, coordinates may be outside the rendering area.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>event</i></dt> 
<dd>the event to modify.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the event is converted or doesn't need conversion, or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RenderCoordinatesFromWindow</b>(3)</p>
