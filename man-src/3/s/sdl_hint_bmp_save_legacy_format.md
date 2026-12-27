---
title: "SDL_HINT_BMP_SAVE_LEGACY_FORMAT(3)"
name: "sdl_hint_bmp_save_legacy_format"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_bmp_save_legacy_format/"
description: "SDL_HINT_BMP_SAVE_LEGACY_FORMAT – Prevent SDL from using version 4 of the bitmap header when saving BMPs."
---

<p>SDL_HINT_BMP_SAVE_LEGACY_FORMAT – Prevent SDL from using version 4 of the bitmap header when saving BMPs.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_BMP_SAVE_LEGACY_FORMAT "SDL_BMP_SAVE_LEGACY_FORMAT"</code></pre><h2>DESCRIPTION</h2>
<p>The bitmap header version 4 is required for proper alpha channel support and SDL will use it when required. Should this not be desired, this hint can force the use of the 40 byte header version which is supported everywhere.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Surfaces with a colorkey or an alpha channel are saved to a 32-bit BMP file with an alpha mask. SDL will use the bitmap header version 4 and set the alpha mask accordingly. (default)</p>
<p>• &quot;1&quot;: Surfaces with a colorkey or an alpha channel are saved to a 32-bit BMP file without an alpha mask. The alpha channel data will be in the file, but applications are going to ignore it.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
