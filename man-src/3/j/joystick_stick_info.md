---
title: "joystick_stick_info(3)"
name: "joystick_stick_info"
section: "3"
letter: "j"
url: "/docs/linux/man/3-joystick_stick_info/"
description: "JOYSTICK_STICK_INFO – Stores joystick stick information. Allegro game programming library."
---

<p>JOYSTICK_STICK_INFO – Stores joystick stick information. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
typedef struct JOYSTICK_STICK_INFO</code></pre><h2>DESCRIPTION</h2>
<pre>   int flags;                       - status flags for this
                                      input
   int num_axis;                    - how many axes do we
                                      have? (note the misspelling)
   JOYSTICK_AXIS_INFO axis[n];      - axis state information
   char *name;                      - description of this
                                      input
   </pre>
<p>Read chapter &quot;Joystick routines&quot; for a description on how to obtain/use this structure.</p>
 <h2>SEE ALSO</h2>
<p><b>joy</b>(3alleg4)</p>
