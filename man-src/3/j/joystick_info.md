---
title: "joystick_info(3)"
name: "joystick_info"
section: "3"
letter: "j"
url: "/docs/linux/man/3-joystick_info/"
description: "JOYSTICK_INFO – Stores information about joysticks. Allegro game programming library."
---

<p>JOYSTICK_INFO – Stores information about joysticks. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
typedef struct JOYSTICK_INFO</code></pre><h2>DESCRIPTION</h2>
<pre>   int flags;                       - status flags for this
                                      joystick
   int num_sticks;                  - how many stick inputs?
   int num_buttons;                 - how many buttons?
   JOYSTICK_STICK_INFO stick[n];    - stick state information
   JOYSTICK_BUTTON_INFO button[n];  - button state information
   </pre>
<p>Read chapter &quot;Joystick routines&quot; for a description on how to obtain/use this structure.</p>
 <h2>SEE ALSO</h2>
<p><b>joy</b>(3alleg4)</p>
