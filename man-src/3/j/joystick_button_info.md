---
title: "JOYSTICK_BUTTON_INFO(3)"
name: "joystick_button_info"
section: "3"
letter: "j"
url: "/docs/linux/man/3-joystick_button_info/"
description: "JOYSTICK_BUTTON_INFO – Stores joystick button information. Allegro game programming library."
---

<p>JOYSTICK_BUTTON_INFO – Stores joystick button information. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
typedef struct JOYSTICK_BUTTON_INFO</code></pre><h2>DESCRIPTION</h2>
<pre>   int b;                           - boolean on/off flag
   char *name;                      - description of this
                                      button
   </pre>
<p>Read chapter &quot;Joystick routines&quot; for a description on how to obtain/use this structure.</p>
 <h2>SEE ALSO</h2>
<p><b>joy</b>(3alleg4)</p>
