---
title: "al_append_native_text_log(3)"
name: "al_append_native_text_log"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_append_native_text_log/"
description: "al_append_native_text_log – Allegro 5 API"
---

<p>al_append_native_text_log – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
void al_append_native_text_log(ALLEGRO_TEXTLOG *textlog,
   char const *format, ...)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Appends a line of text to the message log window and scrolls to the bottom (if the line would not be visible otherwise). This works like printf. A line is continued until you add a newline character.</p>
<p>If the window is NULL then this function will fall back to calling printf. This makes it convenient to support logging to a window or a terminal.</p>
