---
title: "al_apply_window_constraints(3)"
name: "al_apply_window_constraints"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_apply_window_constraints/"
description: "al_apply_window_constraints – Allegro 5 API"
---

<p>al_apply_window_constraints – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_apply_window_constraints(ALLEGRO_DISPLAY *display, bool onoff)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Enable or disable previously set constraints by al_set_window_constraints(3alleg5) function.</p>
<p>If enabled, the specified display will be automatically resized to new sizes to conform constraints in next cases:</p>
<dl> 
<dt>•</dt> 
<dd>The specified display is resizable, not maximized and is not in fullscreen mode.</dd> 
<dt>•</dt> 
<dd>If the appropriate current display size (width or height) is less than the value of constraint. Applied to minimum constraints.</dd> 
<dt>•</dt> 
<dd>If the appropriate current display size (width or height) is greater than the value of constraint. Applied to maximum constraints.</dd>
</dl>
<p>Constrains are not applied when a display is toggle from windowed to maximized or fullscreen modes. When a display is toggle from maximized/fullscreen to windowed mode, then the display may be resized as described above. The later case is also possible when a user drags the maximized display via mouse.</p>
<p>If disabled, the specified display will stop using constraints.</p> <h2>SEE ALSO</h2>
<p>al_get_window_constraints(3alleg5), al_set_window_constraints(3alleg5)</p>
