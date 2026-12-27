---
title: "SDL_GetGDKDefaultUser(3)"
name: "sdl_getgdkdefaultuser"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgdkdefaultuser/"
description: "SDL_GetGDKDefaultUser – Gets a reference to the default user handle for GDK."
---

<p>SDL_GetGDKDefaultUser – Gets a reference to the default user handle for GDK.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
bool SDL_GetGDKDefaultUser(XUserHandle *outUserHandle);</code></pre><h2>DESCRIPTION</h2>
<p>This is effectively a synchronous version of XUserAddAsync, which always prefers the default user and allows a sign-in UI.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>outUserHandle</i></dt> 
<dd>a pointer to be filled in with the default user handle.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
