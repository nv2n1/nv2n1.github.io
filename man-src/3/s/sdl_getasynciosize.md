---
title: "SDL_GetAsyncIOSize(3)"
name: "sdl_getasynciosize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getasynciosize/"
description: "SDL_GetAsyncIOSize – Use this function to get the size of the data stream in an SDL_AsyncIO."
---

<p>SDL_GetAsyncIOSize – Use this function to get the size of the data stream in an <b>SDL_AsyncIO</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_asyncio.h&gt;
Sint64 SDL_GetAsyncIOSize(SDL_AsyncIO *asyncio);</code></pre><h2>DESCRIPTION</h2>
<p>This call is _not_ asynchronous; it assumes that obtaining this info is a non-blocking operation in most reasonable cases.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>asyncio</i></dt> 
<dd>the <b>SDL_AsyncIO</b> to get the size of the data stream from.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the size of the data stream in the <b>SDL_IOStream</b> on success or a negative error code on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
