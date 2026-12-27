---
title: "SDL_InsertTrayEntryAt(3)"
name: "sdl_inserttrayentryat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_inserttrayentryat/"
description: "SDL_InsertTrayEntryAt – Insert a tray entry at a given position."
---

<p>SDL_InsertTrayEntryAt – Insert a tray entry at a given position.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
SDL_TrayEntry * SDL_InsertTrayEntryAt(SDL_TrayMenu *menu, int pos, const char *label, SDL_TrayEntryFlags flags);</code></pre><h2>DESCRIPTION</h2>
<p>If label is NULL, the entry will be a separator. Many functions won't work for an entry that is a separator.</p>
<p>An entry does not need to be destroyed; it will be destroyed with the tray.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>menu</i></dt> 
<dd>the menu to append the entry to.</dd> 
<dt><i>pos</i></dt> 
<dd>the desired position for the new entry. Entries at or following this place will be moved. If pos is -1, the entry is appended.</dd> 
<dt><i>label</i></dt> 
<dd>the text to be displayed on the entry, in UTF-8 encoding, or NULL for a separator.</dd> 
<dt><i>flags</i></dt> 
<dd>a combination of flags, some of which are mandatory.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the newly created entry, or NULL if pos is out of bounds.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the tray.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_TrayEntryFlags</b>(3type), <b>SDL_GetTrayEntries</b>(3), <b>SDL_RemoveTrayEntry</b>(3), <b>SDL_GetTrayEntryParent</b>(3)</p>
