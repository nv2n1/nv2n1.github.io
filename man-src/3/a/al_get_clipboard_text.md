---
title: "al_get_clipboard_text(3)"
name: "al_get_clipboard_text"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_clipboard_text/"
description: "al_get_clipboard_text – Allegro 5 API"
---

<p>al_get_clipboard_text – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
char *al_get_clipboard_text(ALLEGRO_DISPLAY *display)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function returns a pointer to a string, allocated with al_malloc(3alleg5) with the text contents of the clipboard if available. If no text is available on the clipboard then this function returns NULL. You must call al_free(3alleg5) on the returned pointer when you don’t need it anymore.</p>
<p>Beware that text on the clipboard on Windows may be in Windows format, that is, it may have carriage return newline combinations for the line endings instead of regular newlines for the line endings on Linux or OSX.</p> <h2>SINCE</h2>
<p>5.1.12</p> <h2>SEE ALSO</h2>
<p>al_set_clipboard_text(3alleg5), al_clipboard_has_text(3alleg5)</p>
