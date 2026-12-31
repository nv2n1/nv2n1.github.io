---

title: "install_joystick(3)"
name: "install_joystick"
section: "3"
letter: "i"
url: "/docs/linux/man/3-install_joystick/"
description: "install_joystick – Initialises the joystick. Allegro game programming library."
---

<p>install_joystick – Initialises the joystick. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int install_joystick(int type);</code></pre><h2>DESCRIPTION</h2>
<p>Installs Allegro's joystick handler, and calibrates the centre position values. The type parameter should usually be JOY_TYPE_AUTODETECT, or see the platform specific documentation for a list of the available drivers. You must call this routine before using any other joystick functions, and you should make sure that all joysticks are in the middle position at the time. Example:</p>

<pre>   textout_centre_ex(screen, font,
                     &quot;Center the joystick and press a key&quot;,
                     SCREEN_W/2, SCREEN_H/2, red_color, -1);
   readkey();
   if (install_joystick(JOY_TYPE_AUTODETECT) != 0)
      abort_on_error(&quot;Error initialising joystick!&quot;);</pre> <h2>RETURN VALUE</h2>
<p>Returns zero on success. As soon as you have installed the joystick module, you will be able to read the button state and digital (on/off toggle) direction information, which may be enough for some games. If you want to get full analogue input, though, you need to use the calibrate_joystick() functions to measure the exact range of the inputs: see below.</p>
 <h2>SEE ALSO</h2>
<p><b>remove_joystick</b>(3alleg4), <b>num_joysticks</b>(3alleg4), <b>load_joystick_data</b>(3alleg4), <b>calibrate_joystick</b>(3alleg4), <b>calibrate_joystick_name</b>(3alleg4), <b>poll_joystick</b>(3alleg4), <b>exjoy</b>(3alleg4)</p>
