---
title: "al_win_remove_window_callback(3)"
name: "al_win_remove_window_callback"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_win_remove_window_callback/"
description: "al_win_remove_window_callback – Allegro 5 API"
---

<p>al_win_remove_window_callback – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_windows.h&gt;
bool al_win_remove_window_callback(ALLEGRO_DISPLAY *display,
   bool (*callback)(ALLEGRO_DISPLAY *display, UINT message, WPARAM wparam,
   LPARAM lparam, LRESULT *result, void *userdata), void *userdata)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Removes the callback that was previously registered with al_win_add_window_callback(3alleg5). The userdata pointer must be the same as what was used during the registration of the callback.</p>
<p>Returns true if the callback was removed.</p> <h2>SINCE</h2>
<p>5.1.2</p>
