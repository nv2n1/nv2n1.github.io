---
title: "al_set_mouse_wheel_precision(3)"
name: "al_set_mouse_wheel_precision"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_mouse_wheel_precision/"
description: "al_set_mouse_wheel_precision – Allegro 5 API"
---

<p>al_set_mouse_wheel_precision – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_mouse_wheel_precision(int precision)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets the precision of the mouse wheel (the z and w coordinates). This precision manifests itself as a multiplier on the dz and dw fields in mouse events. It also affects the z and w fields of events and ALLEGRO_MOUSE_STATE(3alleg5), but not in a simple way if you alter the precision often, so it is suggested to reset those axes to 0 when you change precision. Setting this to a high value allows you to detect small changes in those two axes for some high precision mice. A flexible way of using this precision is to set it to a high value (120 is likely sufficient for most, if not all, mice) and use a floating point dz and dw like so:</p>
<dl> 
 
<dd> <pre>al_set_mouse_wheel_precision(120);
ALLEGRO_EVENT event;
al_wait_for_event(event_queue, &amp;event);
if (event.type == ALLEGRO_EVENT_MOUSE_AXES) {
  double dz = (double)event.mouse.dz / al_get_mouse_wheel_precision();
  /* Use dz in some way... */
}
    </pre> </dd>
</dl>
<p>Precision is set to 1 by default. It is impossible to set it to a lower precision than that.</p> <h2>SINCE</h2>
<p>5.1.10</p> <h2>SEE ALSO</h2>
<p>al_get_mouse_wheel_precision(3alleg5)</p>
