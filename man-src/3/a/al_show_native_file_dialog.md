---
title: "al_show_native_file_dialog(3)"
name: "al_show_native_file_dialog"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_show_native_file_dialog/"
description: "al_show_native_file_dialog – Allegro 5 API"
---

<p>al_show_native_file_dialog – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
bool al_show_native_file_dialog(ALLEGRO_DISPLAY *display,
   ALLEGRO_FILECHOOSER *dialog)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Show the dialog window. The display may be NULL, otherwise the given display is treated as the parent if possible.</p>
<p>This function blocks the calling thread until it returns, so you may want to spawn a thread with al_create_thread(3alleg5) and call it from inside that thread.</p>
<p>Returns true on success, false on failure.</p> <p><i>Note:</i> On Android, ALLEGRO_EVENT_DISPLAY_HALT_DRAWING(3alleg5) and ALLEGRO_EVENT_DISPLAY_RESUME_DRAWING(3alleg5) need to be handled before this function returns. This means that you must call it from a different thread.</p>
