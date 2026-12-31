---
title: "poll_joystick(3)"
name: "poll_joystick"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poll_joystick/"
description: "poll_joystick – Polls the joystick. Allegro game programming library."
---

<p>poll_joystick – Polls the joystick. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int poll_joystick();</code></pre><h2>DESCRIPTION</h2>
<p>The joystick handler is not interrupt driven, so you need to call this function every now and again to update the global position values. Example:</p>

<pre>   do {
      /* Get joystick input */
      poll_joystick();
      
      /* Process input for the first joystick */
      if (joy[0].button[0].b)
         first_button_pressed();
   
      if (joy[0].button[1].b)
         second_button_pressed();
      ...
   } while(!done);</pre> <h2>RETURN VALUE</h2>
<p>Returns zero on success or a negative number on failure (usually because no joystick driver was installed).</p>
 <h2>SEE ALSO</h2>
<p><b>install_joystick</b>(3alleg4), <b>joy</b>(3alleg4), <b>num_joysticks</b>(3alleg4), <b>exjoy</b>(3alleg4)</p>
