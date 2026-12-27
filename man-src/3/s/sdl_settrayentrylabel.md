---
title: "SDL_SetTrayEntryLabel(3)"
name: "sdl_settrayentrylabel"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_settrayentrylabel/"
description: "SDL_SetTrayEntryLabel – Sets the label of an entry."
---

<p>SDL_SetTrayEntryLabel – Sets the label of an entry.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
void SDL_SetTrayEntryLabel(SDL_TrayEntry *entry, const char *label);</code></pre><h2>DESCRIPTION</h2>
<p>An entry cannot change between a separator and an ordinary entry; that is, it is not possible to set a non-NULL label on an entry that has a NULL label (separators), or to set a NULL label to an entry that has a non-NULL label. The function will silently fail if that happens.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>entry</i></dt> 
<dd>the entry to be updated.</dd> 
<dt><i>label</i></dt> 
<dd>the new label for the entry in UTF-8 encoding.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the tray.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetTrayEntries</b>(3), <b>SDL_InsertTrayEntryAt</b>(3), <b>SDL_GetTrayEntryLabel</b>(3)</p>
