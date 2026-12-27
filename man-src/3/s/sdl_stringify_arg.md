---
title: "SDL_STRINGIFY_ARG(3)"
name: "sdl_stringify_arg"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_stringify_arg/"
description: "SDL_STRINGIFY_ARG – Macro useful for building other macros with strings in them."
---

<p>SDL_STRINGIFY_ARG – Macro useful for building other macros with strings in them.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_STRINGIFY_ARG(arg)  #arg</code></pre><h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>arg</i></dt> 
<dd>the text to turn into a string literal.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
