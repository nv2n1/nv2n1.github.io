---
title: "SDL_ShowMessageBox(3)"
name: "sdl_showmessagebox"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_showmessagebox/"
description: "SDL_ShowMessageBox – Create a modal message box."
---

<p>SDL_ShowMessageBox – Create a modal message box.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_messagebox.h&gt;
bool SDL_ShowMessageBox(const SDL_MessageBoxData *messageboxdata, int *buttonid);</code></pre><h2>DESCRIPTION</h2>
<p>If your needs aren't complex, it might be easier to use <b>SDL_ShowSimpleMessageBox</b>.</p>
<p>This function should be called on the thread that created the parent window, or on the main thread if the messagebox has no parent. It will block execution of that thread until the user clicks a button or closes the messagebox.</p>
<p>This function may be called at any time, even before <b>SDL_Init</b>(). This makes it useful for reporting errors like a failure to create a renderer or OpenGL context.</p>
<p>On X11, SDL rolls its own dialog box with X11 primitives instead of a formal toolkit like GTK+ or Qt.</p>
<p>Note that if <b>SDL_Init</b>() would fail because there isn't any available video target, this function is likely to fail for the same reasons. If this is a concern, check the return value from this function and fall back to writing to stderr if you can.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>messageboxdata</i></dt> 
<dd>the <b>SDL_MessageBoxData</b> structure with title, text and other options.</dd> 
<dt><i>buttonid</i></dt> 
<dd>the pointer to which user id of hit button should be copied.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ShowSimpleMessageBox</b>(3)</p>
