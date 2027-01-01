---
title: "al_open_native_text_log(3)"
name: "al_open_native_text_log"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_open_native_text_log/"
description: "al_open_native_text_log – Allegro 5 API"
---

<p>al_open_native_text_log – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
ALLEGRO_TEXTLOG *al_open_native_text_log(char const *title, int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Opens a window to which you can append log messages with al_append_native_text_log(3alleg5). This can be useful for debugging if you don’t want to depend on a console being available.</p>
<p>Use al_close_native_text_log(3alleg5) to close the window again.</p>
<p>The flags available are:</p>
<dl> 
<dt>ALLEGRO_TEXTLOG_NO_CLOSE</dt> 
<dd>Prevent the window from having a close button. Otherwise, if the close button is pressed, an event is generated; see al_get_native_text_log_event_source(3alleg5).</dd> 
<dt>ALLEGRO_TEXTLOG_MONOSPACE</dt> 
<dd>Use a monospace font to display the text.</dd>
</dl>
<p>Returns NULL if there was an error opening the window, or if text log windows are not implemented on the platform.</p> <p><i>Note:</i> On Android, logs can be viewed using logcat.</p> <h2>SEE ALSO</h2>
<p>al_append_native_text_log(3alleg5), al_close_native_text_log(3alleg5)</p>
