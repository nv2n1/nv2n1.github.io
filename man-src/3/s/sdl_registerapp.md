---
title: "SDL_RegisterApp(3)"
name: "sdl_registerapp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_registerapp/"
description: "SDL_RegisterApp – Register a win32 window class for SDL's use."
---

<p>SDL_RegisterApp – Register a win32 window class for SDL's use.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_main.h&gt;
bool SDL_RegisterApp(const char *name, Uint32 style, void *hInst);</code></pre><h2>DESCRIPTION</h2>
<p>This can be called to set the application window class at startup. It is safe to call this multiple times, as long as every call is eventually paired with a call to <b>SDL_UnregisterApp</b>, but a second registration attempt while a previous registration is still active will be ignored, other than to increment a counter.</p>
<p>Most applications do not need to, and should not, call this directly; SDL will call it when initializing the video subsystem.</p>
<p>If <b>name</b> is NULL, SDL currently uses <b>(CS_BYTEALIGNCLIENT | CS_OWNDC)</b> for the style, regardless of what is specified here.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>the window class name, in UTF-8 encoding. If NULL, SDL currently uses <b></b>&quot;<b>SDL_app</b>&quot; but this isn't guaranteed.</dd> 
<dt><i>style</i></dt> 
<dd>the value to use in WNDCLASSEX::style.</dd> 
<dt><i>hInst</i></dt> 
<dd>the HINSTANCE to use in WNDCLASSEX::hInstance. If zero, SDL will use <b>GetModuleHandle(NULL)</b> instead.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
