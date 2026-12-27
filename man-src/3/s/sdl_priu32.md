---
title: "SDL_PRIu32(3)"
name: "sdl_priu32"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_priu32/"
description: "SDL_PRIu32 – A printf-formatting string for a Uint32 value."
---

<p>SDL_PRIu32 – A printf-formatting string for a <b>Uint32</b> value.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_PRIu32 "u"</code></pre><h2>DESCRIPTION</h2>
<p>Use it like this:</p>

<dl> 
 
<dd> <pre>SDL_Log(&quot;There are %&quot; SDL_PRIu32 &quot; bottles of beer on the wall.&quot;, bottles);
    </pre> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
