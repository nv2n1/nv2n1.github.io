---
title: "al_get_native_text_log_event_source(3)"
name: "al_get_native_text_log_event_source"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_native_text_log_event_source/"
description: "al_get_native_text_log_event_source – Allegro 5 API"
---

<p>al_get_native_text_log_event_source – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
ALLEGRO_EVENT_SOURCE *al_get_native_text_log_event_source(
   ALLEGRO_TEXTLOG *textlog)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Get an event source for a text log window. The possible events are:</p>
<dl> 
<dt>ALLEGRO_EVENT_NATIVE_DIALOG_CLOSE</dt> 
<dd>The window was requested to be closed, either by pressing the close button or pressing Escape on the keyboard. The user.data1 field will hold a pointer to the ALLEGRO_TEXTLOG(3alleg5) which generated the event. The user.data2 field will be 1 if the event was generated as a result of a key press; otherwise it will be zero.</dd>
</dl>
