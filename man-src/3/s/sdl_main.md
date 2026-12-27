---
title: "SDL_main(3)"
name: "sdl_main"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_main/"
description: "SDL_main – An app-supplied function for program entry."
---

<p>SDL_main – An app-supplied function for program entry.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_main.h&gt;
int SDL_main(int argc, char *argv[]);</code></pre><h2>DESCRIPTION</h2>
<p>Apps do not directly create this function; they should create a standard ANSI-C <b>main</b> function instead. If SDL needs to insert some startup code before <b>main</b> runs, or the platform doesn't actually _use_ a function called &quot;main&quot;, SDL will do some macro magic to redefine <b>main</b> to <b>SDL_main</b> and provide its own <b>main</b>.</p>
<p>Apps should include <b>SDL_main.h</b> in the same file as their <b>main</b> function, and they should not use that symbol for anything else in that file, as it might get redefined.</p>
<p>This function is only provided by the app if it isn't using <b>SDL_MAIN_USE_CALLBACKS</b>.</p>
<p>Program startup is a surprisingly complex topic. Please see [README-main-functions](README-main-functions), (or docs/README-main-functions.md in the source tree) for a more detailed explanation.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>argc</i></dt> 
<dd>an ANSI-C style main function's argc.</dd> 
<dt><i>argv</i></dt> 
<dd>an ANSI-C style main function's argv.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an ANSI-C main return code; generally 0 is considered successful program completion, and small non-zero values are considered errors.</p>
 <h2>THREAD SAFETY</h2>
<p>This is the program entry point.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
