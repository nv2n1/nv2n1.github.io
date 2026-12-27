---
title: "SDL_GetDirect3D9AdapterIndex(3)"
name: "sdl_getdirect3d9adapterindex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getdirect3d9adapterindex/"
description: "SDL_GetDirect3D9AdapterIndex – Get the D3D9 adapter index that matches the specified display."
---

<p>SDL_GetDirect3D9AdapterIndex – Get the D3D9 adapter index that matches the specified display.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
int SDL_GetDirect3D9AdapterIndex(SDL_DisplayID displayID);</code></pre><h2>DESCRIPTION</h2>
<p>The returned adapter index can be passed to <b>IDirect3D9::CreateDevice</b> and controls on which monitor a full screen application will appear.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>displayID</i></dt> 
<dd>the instance of the display to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the D3D9 adapter index on success or -1 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
