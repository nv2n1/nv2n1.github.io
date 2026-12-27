---
title: "SDL_PRIX64(3)"
name: "sdl_prix64"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_prix64/"
description: "SDL_PRIX64 – A printf-formatting string for a Uint64 value as upper-case hexadecimal."
---

<p>SDL_PRIX64 – A printf-formatting string for a <b>Uint64</b> value as upper-case hexadecimal.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_PRIX64 "llX"</code></pre><h2>DESCRIPTION</h2>
<p>Use it like this:</p>

<dl> 
 
<dd> <pre>SDL_Log(&quot;There are %&quot; SDL_PRIX64 &quot; bottles of beer on the wall.&quot;, bottles);
    </pre> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
