---
title: "SDL_FunctionPointer(3)"
name: "sdl_functionpointer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_functionpointer/"
description: "SDL_FunctionPointer – A generic function pointer."
---

<p>SDL_FunctionPointer – A generic function pointer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
typedef void (*SDL_FunctionPointer)(void);</code></pre><h2>DESCRIPTION</h2>
<p>In theory, generic function pointers should use this, instead of <b>void *</b>, since some platforms could treat code addresses differently than data addresses. Although in current times no popular platforms make this distinction, it is more correct and portable to use the correct type for a generic pointer.</p>
<p>If for some reason you need to force this typedef to be an actual <b>void *</b>, perhaps to work around a compiler or existing code, you can define <b>SDL_FUNCTION_POINTER_IS_VOID_POINTER</b> before including any SDL headers.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
