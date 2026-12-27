---
title: "SDL_DialogFileFilter(3)"
name: "sdl_dialogfilefilter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_dialogfilefilter/"
description: "SDL_DialogFileFilter – An entry for filters for file dialogs."
---

<p>SDL_DialogFileFilter – An entry for filters for file dialogs.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_dialog.h&gt;
typedef struct SDL_DialogFileFilter
{
    const char *name;
    const char *pattern;
} SDL_DialogFileFilter;</code></pre><h2>DESCRIPTION</h2>
<p><b>name</b> is a user-readable label for the filter (for example, &quot;Office document&quot;).</p>
<p><b>pattern</b> is a semicolon-separated list of file extensions (for example, &quot;doc;docx&quot;). File extensions may only contain alphanumeric characters, hyphens, underscores and periods. Alternatively, the whole string can be a single asterisk (&quot;*&quot;), which serves as an &quot;All files&quot; filter.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DialogFileCallback</b>(3type), <b>SDL_ShowOpenFileDialog</b>(3), <b>SDL_ShowSaveFileDialog</b>(3), <b>SDL_ShowOpenFolderDialog</b>(3), <b>SDL_ShowFileDialogWithProperties</b>(3)</p>
