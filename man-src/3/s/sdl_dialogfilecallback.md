---
title: "SDL_DialogFileCallback(3)"
name: "sdl_dialogfilecallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_dialogfilecallback/"
description: "SDL_DialogFileCallback – Callback used by file dialog functions."
---

<p>SDL_DialogFileCallback – Callback used by file dialog functions.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_dialog.h&gt;
typedef void (SDLCALL *SDL_DialogFileCallback)(void *userdata, const char * const *filelist, int filter);</code></pre><h2>DESCRIPTION</h2>
<p>The specific usage is described in each function.</p>
<p>If <b>filelist</b> is:</p>
<p>• NULL, an error occurred. Details can be obtained with <b>SDL_GetError</b>().</p>
<p>• A pointer to NULL, the user either didn't choose any file or canceled the dialog.</p>
<p>• A pointer to <b></b>non-<b>NULL</b>, the user chose one or more files. The argument is a null-terminated array of pointers to UTF-8 encoded strings, each containing a path.</p>
<p>The filelist argument should not be freed; it will automatically be freed when the callback returns.</p>
<p>The filter argument is the index of the filter that was selected, or -1 if no filter was selected or if the platform or method doesn't support fetching the selected filter.</p>
<p>In Android, the <b>filelist</b> are <b>content://</b> URIs. They should be opened using <b>SDL_IOFromFile</b>() with appropriate modes. This applies both to open and save file dialog.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>an app-provided pointer, for the callback's use.</dd> 
<dt><i>filelist</i></dt> 
<dd>the file(s) chosen by the user.</dd> 
<dt><i>filter</i></dt> 
<dd>index of the selected filter.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DialogFileFilter</b>(3type), <b>SDL_ShowOpenFileDialog</b>(3), <b>SDL_ShowSaveFileDialog</b>(3), <b>SDL_ShowOpenFolderDialog</b>(3), <b>SDL_ShowFileDialogWithProperties</b>(3)</p>
