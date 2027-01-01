---
title: "JOYSTICK_AXIS_INFO(3)"
name: "joystick_axis_info"
section: "3"
letter: "j"
url: "/docs/linux/man/3-joystick_axis_info/"
description: "JOYSTICK_AXIS_INFO – Stores joystick axis information. Allegro game programming library."
---

<p>JOYSTICK_AXIS_INFO – Stores joystick axis information. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
typedef struct JOYSTICK_AXIS_INFO</code></pre><h2>DESCRIPTION</h2>
<pre>   int pos;                         - analogue axis position
   int d1, d2;                      - digital axis position
   char *name;                      - description of this axis
   </pre>
<p>Read chapter &quot;Joystick routines&quot; for a description on how to obtain/use this structure.</p>
 <h2>SEE ALSO</h2>
<p><b>joy</b>(3alleg4)</p>
