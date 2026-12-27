---
title: "SDL_GetDisplayProperties(3)"
name: "sdl_getdisplayproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getdisplayproperties/"
description: "SDL_GetDisplayProperties – Get the properties associated with a display."
---

<p>SDL_GetDisplayProperties – Get the properties associated with a display.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_PropertiesID SDL_GetDisplayProperties(SDL_DisplayID displayID);</code></pre><h2>DESCRIPTION</h2>
<p>The following read-only properties are provided by SDL:</p>
<p>• <b>SDL_PROP_DISPLAY_HDR_ENABLED_BOOLEAN</b>: true if the display has HDR headroom above the SDR white point. This is for informational and diagnostic purposes only, as not all platforms provide this information at the display level.</p>
<p>On KMS/DRM:</p>
<p>• <b>SDL_PROP_DISPLAY_KMSDRM_PANEL_ORIENTATION_NUMBER</b>: the &quot;panel orientation&quot; property for the display in degrees of clockwise rotation. Note that this is provided only as a hint, and the application is responsible for any coordinate transformations needed to conform to the requested display orientation.</p>
<p>On Wayland:</p>
<p>• <b>SDL_PROP_DISPLAY_WAYLAND_WL_OUTPUT_POINTER</b>: the wl_output associated with the display</p>
<p>On Windows:</p>
<p>• <b>SDL_PROP_DISPLAY_WINDOWS_HMONITOR_POINTER</b>: the monitor handle (HMONITOR) associated with the display</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>displayID</i></dt> 
<dd>the instance ID of the display to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid property ID on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
