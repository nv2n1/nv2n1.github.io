---
title: "SDLMAIN_DECLSPEC(3)"
name: "sdlmain_declspec"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdlmain_declspec/"
description: "SDLMAIN_DECLSPEC – A macro to tag a main entry point function as exported."
---

<p>SDLMAIN_DECLSPEC – A macro to tag a main entry point function as exported.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_main.h&gt;
#define SDLMAIN_DECLSPEC</code></pre><h2>DESCRIPTION</h2>
<p>Most platforms don't need this, and the macro will be defined to nothing. Some, like Android, keep the entry points in a shared library and need to explicitly export the symbols.</p>
<p>External code rarely needs this, and if it needs something, it's almost always <b>SDL_DECLSPEC</b> instead.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DECLSPEC</b>(3)</p>
