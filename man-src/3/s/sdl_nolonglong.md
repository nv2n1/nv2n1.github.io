---
title: "SDL_NOLONGLONG(3)"
name: "sdl_nolonglong"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_nolonglong/"
description: "SDL_NOLONGLONG – Don't let SDL use \"long long\" C types."
---

<p>SDL_NOLONGLONG – Don't let SDL use &quot;long long&quot; C types.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_NOLONGLONG 1</code></pre><h2>DESCRIPTION</h2>
<p>SDL will define this if it believes the compiler doesn't understand the &quot;long long&quot; syntax for C datatypes. This can happen on older compilers.</p>
<p>If _your_ compiler doesn't support &quot;long long&quot; but SDL doesn't know it, it is safe to define this yourself to build against the SDL headers.</p>
<p>If this is defined, it will remove access to some C runtime support functions, like <b>SDL_ulltoa</b> and <b>SDL_strtoll</b> that refer to this datatype explicitly. The rest of SDL will still be available.</p>
<p>SDL's own source code cannot be built with a compiler that has this defined, for various technical reasons.</p>
