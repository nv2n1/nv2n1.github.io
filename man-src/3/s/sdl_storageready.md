---
title: "SDL_StorageReady(3)"
name: "sdl_storageready"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_storageready/"
description: "SDL_StorageReady – Checks if the storage container is ready to use."
---

<p>SDL_StorageReady – Checks if the storage container is ready to use.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_storage.h&gt;
bool SDL_StorageReady(SDL_Storage *storage);</code></pre><h2>DESCRIPTION</h2>
<p>This function should be called in regular intervals until it returns true - however, it is not recommended to spinwait on this call, as the backend may depend on a synchronous message loop. You might instead poll this in your game's main loop while processing events and drawing a loading screen.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>storage</i></dt> 
<dd>a storage container to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the container is ready, false otherwise.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
