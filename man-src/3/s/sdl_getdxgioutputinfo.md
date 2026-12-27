---
title: "SDL_GetDXGIOutputInfo(3)"
name: "sdl_getdxgioutputinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getdxgioutputinfo/"
description: "SDL_GetDXGIOutputInfo – Get the DXGI Adapter and Output indices for the specified display."
---

<p>SDL_GetDXGIOutputInfo – Get the DXGI Adapter and Output indices for the specified display.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
bool SDL_GetDXGIOutputInfo(SDL_DisplayID displayID, int *adapterIndex, int *outputIndex);</code></pre><h2>DESCRIPTION</h2>
<p>The DXGI Adapter and Output indices can be passed to <b>EnumAdapters</b> and <b>EnumOutputs</b> respectively to get the objects required to create a DX10 or DX11 device and swap chain.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>displayID</i></dt> 
<dd>the instance of the display to query.</dd> 
<dt><i>adapterIndex</i></dt> 
<dd>a pointer to be filled in with the adapter index.</dd> 
<dt><i>outputIndex</i></dt> 
<dd>a pointer to be filled in with the output index.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
