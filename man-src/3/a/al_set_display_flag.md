---
title: "al_set_display_flag(3)"
name: "al_set_display_flag"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_display_flag/"
description: "al_set_display_flag – Allegro 5 API"
---

<p>al_set_display_flag – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_set_display_flag(ALLEGRO_DISPLAY *display, int flag, bool onoff)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Enable or disable one of the display flags. The flags are the same as for al_set_new_display_flags(3alleg5). The only flags that can be changed after creation are:</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_FULLSCREEN_WINDOW</dd> 
<dt>•</dt> 
<dd>ALLEGRO_FRAMELESS</dd> 
<dt>•</dt> 
<dd>ALLEGRO_MAXIMIZED</dd>
</dl>
<p>Returns true if the driver supports toggling the specified flag else false. You can use al_get_display_flags(3alleg5) to query whether the given display property actually changed.</p> <h2>SINCE</h2>
<p>5.0.7, 5.1.2</p> <h2>SEE ALSO</h2>
<p>al_set_new_display_flags(3alleg5), al_get_display_flags(3alleg5)</p>
