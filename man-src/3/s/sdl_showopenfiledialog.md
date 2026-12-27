---
title: "SDL_ShowOpenFileDialog(3)"
name: "sdl_showopenfiledialog"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_showopenfiledialog/"
description: "SDL_ShowOpenFileDialog – Displays a dialog that lets the user select a file on their filesystem."
---

<p>SDL_ShowOpenFileDialog – Displays a dialog that lets the user select a file on their filesystem.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_dialog.h&gt;
void SDL_ShowOpenFileDialog(SDL_DialogFileCallback callback, void *userdata, SDL_Window *window, const SDL_DialogFileFilter *filters, int nfilters, const char *default_location, bool allow_many);</code></pre><h2>DESCRIPTION</h2>
<p>This is an asynchronous function; it will return immediately, and the result will be passed to the callback.</p>
<p>The callback will be invoked with a null-terminated list of files the user chose. The list will be empty if the user canceled the dialog, and it will be NULL if an error occurred.</p>
<p>Note that the callback may be called from a different thread than the one the function was invoked on.</p>
<p>Depending on the platform, the user may be allowed to input paths that don't yet exist.</p>
<p>On Linux, dialogs may require XDG Portals, which requires DBus, which requires an event-handling loop. Apps that do not use SDL to handle events should add a call to <b>SDL_PumpEvents</b> in their main loop.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>callback</i></dt> 
<dd>a function pointer to be invoked when the user selects a file and accepts, or cancels the dialog, or an error occurs.</dd> 
<dt><i>userdata</i></dt> 
<dd>an optional pointer to pass extra data to the callback when it will be invoked.</dd> 
<dt><i>window</i></dt> 
<dd>the window that the dialog should be modal for, may be NULL. Not all platforms support this option.</dd> 
<dt><i>filters</i></dt> 
<dd>a list of filters, may be NULL. See the <b></b>[<b>SDL_DialogFileFilter</b>]([SDL_DialogFileFilter](SDL_DialogFileFilter)#code-examples) documentation for examples]. Not all platforms support this option, and platforms that do support it may allow the user to ignore the filters. If non-NULL, it must remain valid at least until the callback is invoked.</dd> 
<dt><i>nfilters</i></dt> 
<dd>the number of filters. Ignored if filters is NULL.</dd> 
<dt><i>default_location</i></dt> 
<dd>the default folder or file to start the dialog at, may be NULL. Not all platforms support this option.</dd> 
<dt><i>allow_many</i></dt> 
<dd>if non-zero, the user will be allowed to select multiple entries. Not all platforms support this option.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called only from the main thread. The callback may be invoked from the same thread or from a different one, depending on the OS's constraints.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DialogFileCallback</b>(3type), <b>SDL_DialogFileFilter</b>(3type), <b>SDL_ShowSaveFileDialog</b>(3), <b>SDL_ShowOpenFolderDialog</b>(3), <b>SDL_ShowFileDialogWithProperties</b>(3)</p>
