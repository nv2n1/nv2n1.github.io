---
title: "SDL_FOURCC(3)"
name: "sdl_fourcc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_fourcc/"
description: "SDL_FOURCC – Define a four character code as a Uint32."
---

<p>SDL_FOURCC – Define a four character code as a <b>Uint32</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_FOURCC(A, B, C, D) \
    ((SDL_static_cast(Uint32, SDL_static_cast(Uint8, (A))) &lt;&lt; 0) | \
     (SDL_static_cast(Uint32, SDL_static_cast(Uint8, (B))) &lt;&lt; 8) | \
     (SDL_static_cast(Uint32, SDL_static_cast(Uint8, (C))) &lt;&lt; 16) | \
     (SDL_static_cast(Uint32, SDL_static_cast(Uint8, (D))) &lt;&lt; 24))</code></pre><h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>A</i></dt> 
<dd>the first ASCII character.</dd> 
<dt><i>B</i></dt> 
<dd>the second ASCII character.</dd> 
<dt><i>C</i></dt> 
<dd>the third ASCII character.</dd> 
<dt><i>D</i></dt> 
<dd>the fourth ASCII character.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the four characters converted into a <b>Uint32</b>, one character per-byte.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
