---
title: "IMG_GetClipboardImage(3)"
name: "img_getclipboardimage"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_getclipboardimage/"
description: "IMG_GetClipboardImage – Get the image currently in the clipboard."
---

<p>IMG_GetClipboardImage – Get the image currently in the clipboard.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
SDL_Surface * IMG_GetClipboardImage(void);</code></pre><h2>DESCRIPTION</h2>
<p>When done with the returned surface, the app should dispose of it with a call to SDL_DestroySurface().</p>
 <h2>RETURN VALUE</h2>
<p>Returns a new SDL surface, or NULL if no supported image is available.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
