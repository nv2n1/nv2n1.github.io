---
title: "SDL_COLORSPACETRANSFER(3)"
name: "sdl_colorspacetransfer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_colorspacetransfer/"
description: "SDL_COLORSPACETRANSFER – A macro to retrieve the transfer characteristics of an SDL_Colorspace."
---

<p>SDL_COLORSPACETRANSFER – A macro to retrieve the transfer characteristics of an <b>SDL_Colorspace</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
#define SDL_COLORSPACETRANSFER(cspace)   (SDL_TransferCharacteristics)(((cspace) &gt;&gt; 5) &amp; 0x1F)</code></pre><h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>cspace</i></dt> 
<dd>an <b>SDL_Colorspace</b> to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the <b>SDL_TransferCharacteristics</b> of <b>cspace</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
