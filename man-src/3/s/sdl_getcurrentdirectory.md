---
title: "SDL_GetCurrentDirectory(3)"
name: "sdl_getcurrentdirectory"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getcurrentdirectory/"
description: "SDL_GetCurrentDirectory – Get what the system believes is the \"current working directory.\""
---

<p>SDL_GetCurrentDirectory – Get what the system believes is the &quot;current working directory.&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_filesystem.h&gt;
char * SDL_GetCurrentDirectory(void);</code></pre><h2>DESCRIPTION</h2>
<p>For systems without a concept of a current working directory, this will still attempt to provide something reasonable.</p>
<p>SDL does not provide a means to _change_ the current working directory; for platforms without this concept, this would cause surprises with file access outside of SDL.</p>
<p>The returned path is guaranteed to end with a path separator ('\\' on Windows, '/' on most other platforms).</p>
 <h2>RETURN VALUE</h2>
<p>Returns a UTF-8 string of the current working directory in platform-dependent notation. NULL if there's a problem. This should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
