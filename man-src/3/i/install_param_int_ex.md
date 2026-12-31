---

title: "install_param_int_ex(3)"
name: "install_param_int_ex"
section: "3"
letter: "i"
url: "/docs/linux/man/3-install_param_int_ex/"
description: "install_param_int_ex – Adds or modifies a timer with a customizable parameter. Allegro game programming library."
---

<p>install_param_int_ex – Adds or modifies a timer with a customizable parameter. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int install_param_int_ex(void (*proc)(void *), void *param, int speed);</code></pre><h2>DESCRIPTION</h2>
<p>Like install_int_ex(), but the callback routine will be passed a copy of the specified void pointer parameter. To disable the handler, use remove_param_int() instead of remove_int().</p>
 <h2>SEE ALSO</h2>
<p><b>install_timer</b>(3alleg4), <b>remove_param_int</b>(3alleg4), <b>install_param_int</b>(3alleg4), <b>install_int_ex</b>(3alleg4)</p>
