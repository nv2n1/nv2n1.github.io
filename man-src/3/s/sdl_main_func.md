---
title: "SDL_main_func(3)"
name: "sdl_main_func"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_main_func/"
description: "SDL_main_func – The prototype for the application's main() function"
---

<p>SDL_main_func – The prototype for the application's main() function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_main.h&gt;
typedef int (SDLCALL *SDL_main_func)(int argc, char *argv[]);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>argc</i></dt> 
<dd>an ANSI-C style main function's argc.</dd> 
<dt><i>argv</i></dt> 
<dd>an ANSI-C style main function's argv.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an ANSI-C main return code; generally 0 is considered successful program completion, and small non-zero values are considered errors.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
