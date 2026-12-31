---

title: "enable_hardware_cursor(3)"
name: "enable_hardware_cursor"
section: "3"
letter: "e"
url: "/docs/linux/man/3-enable_hardware_cursor/"
description: "enable_hardware_cursor – Enables the OS hardware cursor. Allegro game programming library."
---

<p>enable_hardware_cursor – Enables the OS hardware cursor. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void enable_hardware_cursor(void);</code></pre><h2>DESCRIPTION</h2>
<p>After calling this function, Allegro will let the operating system draw the mouse cursor instead of doing it itself. This is not possible with all graphics drivers though: you'll need to check the gfx_capabilities flags after calling show_mouse() to see if this works. On some platforms, enabling the hardware cursor causes get_mouse_mickeys() to return only a limited range of values, so you should not call this function if you need mouse mickeys.</p>
 <h2>SEE ALSO</h2>
<p><b>install_mouse</b>(3alleg4), <b>show_mouse</b>(3alleg4), <b>set_mouse_sprite</b>(3alleg4), <b>get_mouse_mickeys</b>(3alleg4), <b>gfx_capabilities</b>(3alleg4), <b>disable_hardware_cursor</b>(3alleg4), <b>show_os_cursor</b>(3alleg4), <b>exsyscur</b>(3alleg4)</p>
