---
title: "al_get_joystick_guid(3)"
name: "al_get_joystick_guid"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_joystick_guid/"
description: "al_get_joystick_guid – Allegro 5 API"
---

<p>al_get_joystick_guid – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_JOYSTICK_GUID al_get_joystick_guid(ALLEGRO_JOYSTICK *joy)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the joystick GUID, that can be used to distinguish joysticks hardware. Despite the name, these do not need to be actually unique to do the limitations of the system that computes them. This can be all zeros when unknown.</p> <h2>SINCE</h2>
<p>5.2.11</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_JOYSTICK_GUID(3alleg5)</p> <p><i>[Unstable API]:</i> New API.</p>
