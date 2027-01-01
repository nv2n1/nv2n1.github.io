---
title: "al_win_add_window_callback(3)"
name: "al_win_add_window_callback"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_win_add_window_callback/"
description: "al_win_add_window_callback – Allegro 5 API"
---

<p>al_win_add_window_callback – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_windows.h&gt;
bool al_win_add_window_callback(ALLEGRO_DISPLAY *display,
   bool (*callback)(ALLEGRO_DISPLAY *display, UINT message, WPARAM wparam,
   LPARAM lparam, LRESULT *result, void *userdata), void *userdata)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The specified callback function will intercept the window’s message before Allegro processes it. If the callback function consumes the event, then it should return true. In that case, Allegro will not do anything with the event.</p>
<p>Optionally, you may use result to customize what Allegro will return return in response to this event. By default, Allegro returns TRUE.</p>
<p>The userdata pointer can be used to supply additional context to the callback function.</p>
<p>The callbacks are executed in the same order they were added.</p>
<p>Returns true if the callback was added.</p> <h2>SINCE</h2>
<p>5.1.2</p>
