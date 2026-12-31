---

title: "disable_hardware_cursor(3)"
name: "disable_hardware_cursor"
section: "3"
letter: "d"
url: "/docs/linux/man/3-disable_hardware_cursor/"
description: "disable_hardware_cursor – Disables the OS hardware cursor. Allegro game programming library."
---

<p>disable_hardware_cursor – Disables the OS hardware cursor. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void disable_hardware_cursor(void);</code></pre><h2>DESCRIPTION</h2>
<p>After calling this function, Allegro will be responsible for drawing the mouse cursor rather than the operating system. On some platforms calling enable_hardware_cursor() makes the return values of get_mouse_mickeys() unreliable. After calling this function, get_mouse_mickeys() returns reliable results again.</p>
 <h2>SEE ALSO</h2>
<p><b>install_mouse</b>(3alleg4), <b>show_mouse</b>(3alleg4), <b>set_mouse_sprite</b>(3alleg4), <b>get_mouse_mickeys</b>(3alleg4), <b>gfx_capabilities</b>(3alleg4), <b>enable_hardware_cursor</b>(3alleg4)</p>
