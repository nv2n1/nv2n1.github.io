---
title: "al_set_system_mouse_cursor(3)"
name: "al_set_system_mouse_cursor"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_system_mouse_cursor/"
description: "al_set_system_mouse_cursor – Allegro 5 API"
---

<p>al_set_system_mouse_cursor – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_set_system_mouse_cursor(ALLEGRO_DISPLAY *display,
   ALLEGRO_SYSTEM_MOUSE_CURSOR cursor_id)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the given system mouse cursor to be the current mouse cursor for the given display. If the cursor is currently `shown' (as opposed to `hidden') the change is immediately visible.</p>
<p>If the cursor doesn’t exist on the current platform another cursor will be silently be substituted.</p>
<p>The cursors are:</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_SYSTEM_MOUSE_CURSOR_DEFAULT</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SYSTEM_MOUSE_CURSOR_ARROW</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SYSTEM_MOUSE_CURSOR_BUSY</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SYSTEM_MOUSE_CURSOR_QUESTION</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SYSTEM_MOUSE_CURSOR_EDIT</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SYSTEM_MOUSE_CURSOR_MOVE</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SYSTEM_MOUSE_CURSOR_RESIZE_N</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SYSTEM_MOUSE_CURSOR_RESIZE_W</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SYSTEM_MOUSE_CURSOR_RESIZE_S</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SYSTEM_MOUSE_CURSOR_RESIZE_E</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SYSTEM_MOUSE_CURSOR_RESIZE_NW</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SYSTEM_MOUSE_CURSOR_RESIZE_SW</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SYSTEM_MOUSE_CURSOR_RESIZE_SE</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SYSTEM_MOUSE_CURSOR_RESIZE_NE</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SYSTEM_MOUSE_CURSOR_PROGRESS</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SYSTEM_MOUSE_CURSOR_PRECISION</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SYSTEM_MOUSE_CURSOR_LINK</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SYSTEM_MOUSE_CURSOR_ALT_SELECT</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SYSTEM_MOUSE_CURSOR_UNAVAILABLE</dd>
</dl>
<p>Returns true on success, false on failure.</p> <h2>SEE ALSO</h2>
<p>al_set_mouse_cursor(3alleg5), al_show_mouse_cursor(3alleg5), al_hide_mouse_cursor(3alleg5)</p>
