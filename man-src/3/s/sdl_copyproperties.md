---
title: "SDL_CopyProperties(3)"
name: "sdl_copyproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_copyproperties/"
description: "SDL_CopyProperties – Copy a group of properties."
---

<p>SDL_CopyProperties – Copy a group of properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_properties.h&gt;
bool SDL_CopyProperties(SDL_PropertiesID src, SDL_PropertiesID dst);</code></pre><h2>DESCRIPTION</h2>
<p>Copy all the properties from one group of properties to another, with the exception of properties requiring cleanup (set using <b>SDL_SetPointerPropertyWithCleanup</b>()), which will not be copied. Any property that already exists on <b>dst</b> will be overwritten.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>the properties to copy.</dd> 
<dt><i>dst</i></dt> 
<dd>the destination properties.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread. This function acquires simultaneous mutex locks on both the source and destination property sets.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
