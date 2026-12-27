---
title: "SDL_ShowFileDialogWithProperties(3)"
name: "sdl_showfiledialogwithproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_showfiledialogwithproperties/"
description: "SDL_ShowFileDialogWithProperties – Create and launch a file dialog with the specified properties."
---

<p>SDL_ShowFileDialogWithProperties – Create and launch a file dialog with the specified properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_dialog.h&gt;
void SDL_ShowFileDialogWithProperties(SDL_FileDialogType type, SDL_DialogFileCallback callback, void *userdata, SDL_PropertiesID props);</code></pre><h2>DESCRIPTION</h2>
<p>These are the supported properties:</p>
<p>• <b>SDL_PROP_FILE_DIALOG_FILTERS_POINTER</b>: a pointer to a list of <b>SDL_DialogFileFilter</b> structs, which will be used as filters for file-based selections. Ignored if the dialog is an &quot;Open Folder&quot; dialog. If non-NULL, the array of filters must remain valid at least until the callback is invoked.</p>
<p>• <b>SDL_PROP_FILE_DIALOG_NFILTERS_NUMBER</b>: the number of filters in the array of filters, if it exists.</p>
<p>• <b>SDL_PROP_FILE_DIALOG_WINDOW_POINTER</b>: the window that the dialog should be modal for.</p>
<p>• <b>SDL_PROP_FILE_DIALOG_LOCATION_STRING</b>: the default folder or file to start the dialog at.</p>
<p>• <b>SDL_PROP_FILE_DIALOG_MANY_BOOLEAN</b>: true to allow the user to select more than one entry.</p>
<p>• <b>SDL_PROP_FILE_DIALOG_TITLE_STRING</b>: the title for the dialog.</p>
<p>• <b>SDL_PROP_FILE_DIALOG_ACCEPT_STRING</b>: the label that the accept button should have.</p>
<p>• <b>SDL_PROP_FILE_DIALOG_CANCEL_STRING</b>: the label that the cancel button should have.</p>
<p>Note that each platform may or may not support any of the properties.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>type</i></dt> 
<dd>the type of file dialog.</dd> 
<dt><i>callback</i></dt> 
<dd>a function pointer to be invoked when the user selects a file and accepts, or cancels the dialog, or an error occurs.</dd> 
<dt><i>userdata</i></dt> 
<dd>an optional pointer to pass extra data to the callback when it will be invoked.</dd> 
<dt><i>props</i></dt> 
<dd>the properties to use.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called only from the main thread. The callback may be invoked from the same thread or from a different one, depending on the OS's constraints.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_FileDialogType</b>(3type), <b>SDL_DialogFileCallback</b>(3type), <b>SDL_DialogFileFilter</b>(3type), <b>SDL_ShowOpenFileDialog</b>(3), <b>SDL_ShowSaveFileDialog</b>(3), <b>SDL_ShowOpenFolderDialog</b>(3)</p>
