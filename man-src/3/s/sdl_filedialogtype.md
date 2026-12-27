---
title: "SDL_FileDialogType(3)"
name: "sdl_filedialogtype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_filedialogtype/"
description: "SDL_FileDialogType – Various types of file dialogs."
---

<p>SDL_FileDialogType – Various types of file dialogs.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_dialog.h&gt;
typedef enum SDL_FileDialogType
{
    SDL_FILEDIALOG_OPENFILE,
    SDL_FILEDIALOG_SAVEFILE,
    SDL_FILEDIALOG_OPENFOLDER
} SDL_FileDialogType;</code></pre><h2>DESCRIPTION</h2>
<p>This is used by <b>SDL_ShowFileDialogWithProperties</b>() to decide what kind of dialog to present to the user.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ShowFileDialogWithProperties</b>(3)</p>
