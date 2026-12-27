---
title: "SDL_PRIs32(3)"
name: "sdl_pris32"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_pris32/"
description: "SDL_PRIs32 – A printf-formatting string for an Sint32 value."
---

<p>SDL_PRIs32 – A printf-formatting string for an <b>Sint32</b> value.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_PRIs32 "d"</code></pre><h2>DESCRIPTION</h2>
<p>Use it like this:</p>

<dl> 
 
<dd> <pre>SDL_Log(&quot;There are %&quot; SDL_PRIs32 &quot; bottles of beer on the wall.&quot;, bottles);
    </pre> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
