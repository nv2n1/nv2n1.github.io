---
title: "push_config_state(3)"
name: "push_config_state"
section: "3"
letter: "p"
url: "/docs/linux/man/3-push_config_state/"
description: "push_config_state – Pushes the current configuration state. Allegro game programming library."
---

<p>push_config_state – Pushes the current configuration state. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void push_config_state();</code></pre><h2>DESCRIPTION</h2>
<p>Pushes the current configuration state (filename, variable values, etc). onto an internal stack, allowing you to select some other config source and later restore the current settings by calling pop_config_state(). This function is mostly intended for internal use by other library functions, for example when you specify a config filename to the save_joystick_data() function, it pushes the config state before switching to the file you specified.</p>
 <h2>SEE ALSO</h2>
<p><b>pop_config_state</b>(3alleg4), <b>set_config_file</b>(3alleg4), <b>save_joystick_data</b>(3alleg4), <b>exconfig</b>(3alleg4)</p>
