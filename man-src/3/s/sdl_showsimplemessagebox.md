---
title: "SDL_ShowSimpleMessageBox(3)"
name: "sdl_showsimplemessagebox"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_showsimplemessagebox/"
description: "SDL_ShowSimpleMessageBox – Display a simple modal message box."
---

<p>SDL_ShowSimpleMessageBox – Display a simple modal message box.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_messagebox.h&gt;
bool SDL_ShowSimpleMessageBox(SDL_MessageBoxFlags flags, const char *title, const char *message, SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>If your needs aren't complex, this function is preferred over <b>SDL_ShowMessageBox</b>.</p>
<p><b>flags</b> may be any of the following:</p>
<p>• <b>SDL_MESSAGEBOX_ERROR</b>: error dialog</p>
<p>• <b>SDL_MESSAGEBOX_WARNING</b>: warning dialog</p>
<p>• <b>SDL_MESSAGEBOX_INFORMATION</b>: informational dialog</p>
<p>This function should be called on the thread that created the parent window, or on the main thread if the messagebox has no parent. It will block execution of that thread until the user clicks a button or closes the messagebox.</p>
<p>This function may be called at any time, even before <b>SDL_Init</b>(). This makes it useful for reporting errors like a failure to create a renderer or OpenGL context.</p>
<p>On X11, SDL rolls its own dialog box with X11 primitives instead of a formal toolkit like GTK+ or Qt.</p>
<p>Note that if <b>SDL_Init</b>() would fail because there isn't any available video target, this function is likely to fail for the same reasons. If this is a concern, check the return value from this function and fall back to writing to stderr if you can.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>flags</i></dt> 
<dd>an <b>SDL_MessageBoxFlags</b> value.</dd> 
<dt><i>title</i></dt> 
<dd>UTF-8 title text.</dd> 
<dt><i>message</i></dt> 
<dd>UTF-8 message text.</dd> 
<dt><i>window</i></dt> 
<dd>the parent window, or NULL for no parent.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ShowMessageBox</b>(3)</p>
