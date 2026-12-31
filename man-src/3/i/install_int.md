---

title: "install_int(3)"
name: "install_int"
section: "3"
letter: "i"
url: "/docs/linux/man/3-install_int/"
description: "install_int – Installs a user timer handler. Allegro game programming library."
---

<p>install_int – Installs a user timer handler. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int install_int(void (*proc)(), int speed);</code></pre><h2>DESCRIPTION</h2>
<p>Installs a user timer handler, with the speed given as the number of milliseconds between ticks. This is the same thing as install_int_ex(proc, MSEC_TO_TIMER(speed)). If you call this routine without having first installed the timer module, install_timer() will be called automatically. Calling again this routine with the same timer handler as parameter allows you to adjust its speed.</p> <h2>RETURN VALUE</h2>
<p>Returns zero on success, or a negative number if there is no room to add a new user timer.</p>
 <h2>SEE ALSO</h2>
<p><b>install_timer</b>(3alleg4), <b>remove_int</b>(3alleg4), <b>install_int_ex</b>(3alleg4), <b>install_param_int</b>(3alleg4), <b>exscn3d</b>(3alleg4), <b>exswitch</b>(3alleg4), <b>extimer</b>(3alleg4), <b>exzbuf</b>(3alleg4)</p>
