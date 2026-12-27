---
title: "SDL_PRIs64(3)"
name: "sdl_pris64"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_pris64/"
description: "SDL_PRIs64 – A printf-formatting string for an Sint64 value."
---

<p>SDL_PRIs64 – A printf-formatting string for an <b>Sint64</b> value.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_PRIs64 "lld"</code></pre><h2>DESCRIPTION</h2>
<p>Use it like this:</p>

<dl> 
 
<dd> <pre>SDL_Log(&quot;There are %&quot; SDL_PRIs64 &quot; bottles of beer on the wall.&quot;, bottles);
    </pre> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
