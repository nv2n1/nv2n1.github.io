---
title: "SDL_LockProperties(3)"
name: "sdl_lockproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_lockproperties/"
description: "SDL_LockProperties – Lock a group of properties."
---

<p>SDL_LockProperties – Lock a group of properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_properties.h&gt;
bool SDL_LockProperties(SDL_PropertiesID props);</code></pre><h2>DESCRIPTION</h2>
<p>Obtain a multi-threaded lock for these properties. Other threads will wait while trying to lock these properties until they are unlocked. Properties must be unlocked before they are destroyed.</p>
<p>The lock is automatically taken when setting individual properties, this function is only needed when you want to set several properties atomically or want to guarantee that properties being queried aren't freed in another thread.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties to lock.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_UnlockProperties</b>(3)</p>
