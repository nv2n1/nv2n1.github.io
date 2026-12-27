---
title: "SDL_GetRevision(3)"
name: "sdl_getrevision"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrevision/"
description: "SDL_GetRevision – Get the code revision of the SDL library that is linked against your program."
---

<p>SDL_GetRevision – Get the code revision of the SDL library that is linked against your program.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_version.h&gt;
const char * SDL_GetRevision(void);</code></pre><h2>DESCRIPTION</h2>
<p>This value is the revision of the code you are linking against and may be different from the code you are compiling with, which is found in the constant <b>SDL_REVISION</b> if you explicitly include <b>SDL_revision</b>.h</p>
<p>The revision is an arbitrary string (a hash value) uniquely identifying the exact revision of the SDL library in use, and is only useful in comparing against other revisions. It is NOT an incrementing number.</p>
<p>If SDL wasn't built from a git repository with the appropriate tools, this will return an empty string.</p>
<p>You shouldn't use this function for anything but logging it for debugging purposes. The string is not intended to be reliable in any way.</p>
 <h2>RETURN VALUE</h2>
<p>Returns an arbitrary string, uniquely identifying the exact revision of the SDL library in use.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetVersion</b>(3)</p>
