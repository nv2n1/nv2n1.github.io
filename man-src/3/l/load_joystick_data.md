---

title: "load_joystick_data(3)"
name: "load_joystick_data"
section: "3"
letter: "l"
url: "/docs/linux/man/3-load_joystick_data/"
description: "load_joystick_data – Loads joystick calibration data. Allegro game programming library."
---

<p>load_joystick_data – Loads joystick calibration data. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int load_joystick_data(const char *filename);</code></pre><h2>DESCRIPTION</h2>
<p>Restores calibration data previously stored by save_joystick_data() or the setup utility. This sets up all aspects of the joystick code: you don't even need to call install_joystick() if you are using this function. Pass a NULL filename to read the data from the currently selected configuration file.</p> <h2>RETURN VALUE</h2>
<p>Returns zero on success: if it fails the joystick state is undefined and you must reinitialise it from scratch.</p>
 <h2>SEE ALSO</h2>
<p><b>install_joystick</b>(3alleg4), <b>save_joystick_data</b>(3alleg4), <b>set_config_file</b>(3alleg4)</p>
