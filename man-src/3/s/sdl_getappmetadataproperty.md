---
title: "SDL_GetAppMetadataProperty(3)"
name: "sdl_getappmetadataproperty"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getappmetadataproperty/"
description: "SDL_GetAppMetadataProperty – Get metadata about your app."
---

<p>SDL_GetAppMetadataProperty – Get metadata about your app.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_init.h&gt;
const char * SDL_GetAppMetadataProperty(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>This returns metadata previously set using <b>SDL_SetAppMetadata</b>() or <b>SDL_SetAppMetadataProperty</b>(). See <b>SDL_SetAppMetadataProperty</b>() for the list of available properties and their meanings.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>the name of the metadata property to get.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the current value of the metadata property, or the default if it is not set, NULL for properties with no default.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, although the string returned is not protected and could potentially be freed if you call <b>SDL_SetAppMetadataProperty</b>() to set that property from another thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetAppMetadata</b>(3), <b>SDL_SetAppMetadataProperty</b>(3)</p>
