---
title: "SDL_LoadFunction(3)"
name: "sdl_loadfunction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_loadfunction/"
description: "SDL_LoadFunction – Look up the address of the named function in a shared object."
---

<p>SDL_LoadFunction – Look up the address of the named function in a shared object.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_loadso.h&gt;
SDL_FunctionPointer SDL_LoadFunction(SDL_SharedObject *handle, const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>This function pointer is no longer valid after calling <b>SDL_UnloadObject</b>().</p>
<p>This function can only look up C function names. Other languages may have name mangling and intrinsic language support that varies from compiler to compiler.</p>
<p>Make sure you declare your function pointers with the same calling convention as the actual library function. Your code will crash mysteriously if you do not do this.</p>
<p>If the requested function doesn't exist, NULL is returned.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>handle</i></dt> 
<dd>a valid shared object handle returned by <b>SDL_LoadObject</b>().  </dd> 
<dt><i>name</i></dt> 
<dd>the name of the function to look up.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the function or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_LoadObject</b>(3)</p>
