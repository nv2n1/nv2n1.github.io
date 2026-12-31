---

title: "install_mouse(3)"
name: "install_mouse"
section: "3"
letter: "i"
url: "/docs/linux/man/3-install_mouse/"
description: "install_mouse – Installs the Allegro mouse handler."
---

<p>install_mouse – Installs the Allegro mouse handler.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int install_mouse();</code></pre><h2>DESCRIPTION</h2>
<p>Installs the Allegro mouse handler. You must do this before using any other mouse functions.</p> <h2>RETURN VALUE</h2>
<p>Returns -1 on failure, zero if the mouse handler is already installed (in which case this function does nothing) and the number of buttons on the mouse if the mouse handler has successfully been installed (ie. this is the first time a handler is installed or you have removed the previous one).</p>
<p>Note that the number of mouse buttons returned by this function is more an indication than a physical reality. With most devices there is no way of telling how many buttons there are, and any user can override the number of mouse buttons returned by this function with a custom configuration file and the variable num_buttons. Even if this value is overridden by the user, the global mouse variables will still report whatever the hardware is sending.</p>
 <h2>SEE ALSO</h2>
<p><b>remove_mouse</b>(3alleg4), <b>poll_mouse</b>(3alleg4), <b>mouse_x</b>(3alleg4), <b>show_mouse</b>(3alleg4), <b>get_mouse_mickeys</b>(3alleg4), <b>position_mouse</b>(3alleg4), <b>set_mouse_range</b>(3alleg4), <b>set_mouse_speed</b>(3alleg4)</p>
