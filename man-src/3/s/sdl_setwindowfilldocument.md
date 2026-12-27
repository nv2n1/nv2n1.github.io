---
title: "SDL_SetWindowFillDocument(3)"
name: "sdl_setwindowfilldocument"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowfilldocument/"
description: "SDL_SetWindowFillDocument – Set the window to fill the current document space (Emscripten only)."
---

<p>SDL_SetWindowFillDocument – Set the window to fill the current document space (Emscripten only).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowFillDocument(SDL_Window *window, bool fill);</code></pre><h2>DESCRIPTION</h2>
<p>This will add or remove the window's <b>SDL_WINDOW_FILL_DOCUMENT</b> flag.</p>
<p>Currently this flag only applies to the Emscripten target.</p>
<p>When enabled, the canvas element fills the entire document. Resize events will be generated as the browser window is resized, as that will adjust the canvas size as well. The canvas will cover anything else on the page, including any controls provided by Emscripten in its generated HTML file (in fact, any elements on the page that aren't the canvas will be moved into a hidden <b>div</b> element).</p>
<p>Often times this is desirable for a browser-based game, but it means several things that we expect of an SDL window on other platforms might not work as expected, such as minimum window sizes and aspect ratios.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window of which to change the fill-document state.</dd> 
<dt><i>fill</i></dt> 
<dd>true to set the window to fill the document, false to disable.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowFlags</b>(3)</p>
