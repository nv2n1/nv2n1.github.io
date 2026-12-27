---
title: "SDL_GetScancodeName(3)"
name: "sdl_getscancodename"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getscancodename/"
description: "SDL_GetScancodeName – Get a human-readable name for a scancode."
---

<p>SDL_GetScancodeName – Get a human-readable name for a scancode.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
const char * SDL_GetScancodeName(SDL_Scancode scancode);</code></pre><h2>DESCRIPTION</h2>
<p><b>Warning</b>: The returned name is by design not stable across platforms, e.g. the name for <b>SDL_SCANCODE_LGUI</b> is &quot;Left GUI&quot; under Linux but &quot;Left Windows&quot; under Microsoft Windows, and some scancodes like <b>SDL_SCANCODE_NONUSBACKSLASH</b> don't have any name at all. There are even scancodes that share names, e.g. <b>SDL_SCANCODE_RETURN</b> and <b>SDL_SCANCODE_RETURN2</b> (both called &quot;Return&quot;). This function is therefore unsuitable for creating a stable cross-platform two-way mapping between strings and scancodes.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>scancode</i></dt> 
<dd>the desired <b>SDL_Scancode</b> to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the name for the scancode. If the scancode doesn't have a name this function returns an empty string (&quot;&quot;).</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetScancodeFromKey</b>(3), <b>SDL_GetScancodeFromName</b>(3), <b>SDL_SetScancodeName</b>(3)</p>
