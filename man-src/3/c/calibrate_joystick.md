---

title: "calibrate_joystick(3)"
name: "calibrate_joystick"
section: "3"
letter: "c"
url: "/docs/linux/man/3-calibrate_joystick/"
description: "calibrate_joystick – Calibrates the specified joystick. Allegro game programming library."
---

<p>calibrate_joystick – Calibrates the specified joystick. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int calibrate_joystick(int n);</code></pre><h2>DESCRIPTION</h2>
<p>Most joysticks need to be calibrated before they can provide full analogue input. This function performs the next operation in the calibration series for the specified stick, assuming that the joystick has been positioned in the manner described by a previous call to calibrate_joystick_name(), returning zero on success. For example, a simple routine to fully calibrate all the joysticks might look like:</p>

<pre>   int i;
   
   for (i=0; i&lt;;num_joysticks; i++) {
      while (joy[i].flags &amp; JOYFLAG_CALIBRATE) {
         char *msg = calibrate_joystick_name(i);
         textprintf_ex(..., &quot;%s, and press a key\n&quot;, msg);
         readkey();
         if (calibrate_joystick(i) != 0) {
            textprintf_ex(..., &quot;oops!\n&quot;);
            readkey();
            exit(1);
         }
      }
   }</pre> <h2>RETURN VALUE</h2>
<p>Returns zero on success, non-zero if the calibration could not be performed successfully.</p>
 <h2>SEE ALSO</h2>
<p><b>install_joystick</b>(3alleg4), <b>calibrate_joystick_name</b>(3alleg4), <b>joy</b>(3alleg4), <b>num_joysticks</b>(3alleg4), <b>exjoy</b>(3alleg4)</p>
