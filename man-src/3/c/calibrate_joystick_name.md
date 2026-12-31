---

title: "calibrate_joystick_name(3)"
name: "calibrate_joystick_name"
section: "3"
letter: "c"
url: "/docs/linux/man/3-calibrate_joystick_name/"
description: "calibrate_joystick_name – Returns the next calibration text string. Allegro game programming library."
---

<p>calibrate_joystick_name – Returns the next calibration text string. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
const char *calibrate_joystick_name(int n);</code></pre><h2>DESCRIPTION</h2>
<p>Pass the number of the joystick you want to calibrate as the parameter.</p> <h2>RETURN VALUE</h2>
<p>Returns a text description for the next type of calibration that will be done on the specified joystick, or NULL if no more calibration is required.</p>
 <h2>SEE ALSO</h2>
<p><b>install_joystick</b>(3alleg4), <b>calibrate_joystick</b>(3alleg4), <b>joy</b>(3alleg4), <b>num_joysticks</b>(3alleg4), <b>exjoy</b>(3alleg4)</p>
