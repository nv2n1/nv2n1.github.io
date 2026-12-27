---
title: "SDL_reinterpret_cast(3)"
name: "sdl_reinterpret_cast"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_reinterpret_cast/"
description: "SDL_reinterpret_cast – Handle a Reinterpret Cast properly whether using C or C++."
---

<p>SDL_reinterpret_cast – Handle a Reinterpret Cast properly whether using C or C++.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_reinterpret_cast(type, expression) reinterpret_cast&lt;type&gt;(expression)  /* or `((type)(expression))` in C */</code></pre><h2>DESCRIPTION</h2>
<p>If compiled as C++, this macro offers a proper C++ reinterpret_cast&lt;&gt;.</p>
<p>If compiled as C, this macro does a normal C-style cast.</p>
<p>This is helpful to avoid compiler warnings in C++.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>type</i></dt> 
<dd>the type to cast the expression to.</dd> 
<dt><i>expression</i></dt> 
<dd>the expression to cast to a different type.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>expression</b>, cast to <b>type</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_static_cast</b>(3), <b>SDL_const_cast</b>(3)</p>
