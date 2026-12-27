---
title: "SDL_PRILLu(3)"
name: "sdl_prillu"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_prillu/"
description: "SDL_PRILLu – A printf-formatting string for a unsigned long long value."
---

<p>SDL_PRILLu – A printf-formatting string for a <b>unsigned long long</b> value.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_PRILLu SDL_PRILL_PREFIX "u"</code></pre><h2>DESCRIPTION</h2>
<p>Use it like this:</p>

<dl> 
 
<dd> <pre>SDL_Log(&quot;There are %&quot; SDL_PRILLu &quot; bottles of beer on the wall.&quot;, bottles);
    </pre> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
