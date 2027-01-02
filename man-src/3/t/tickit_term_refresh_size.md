---
title: "tickit_term_refresh_size(3)"
name: "tickit_term_refresh_size"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_refresh_size/"
description: "tickit_term_get_size, tickit_term_set_size, tickit_term_refresh_size – manage terminal size"
---

<p>tickit_term_get_size, tickit_term_set_size, tickit_term_refresh_size – manage terminal size</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_term_get_size(TickitTerm *tt, int *lines, int *cols);
void tickit_term_set_size(TickitTerm *tt, int lines, int cols);
void tickit_term_refresh_size(TickitTerm *tt);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_get_size</b>() fetches the currently-known size of the terminal into the two integers supplied by pointers.</p>
<p><b>tickit_term_set_size</b>() stores a new size for the terminal into the instance, and invokes any <b>TICKIT_EV_RESIZE</b> event handlers.</p>
<p><b>tickit_term_refresh_size</b>() queries the size of the terminal by using the <b>TIOCGWINSZ</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) call on the currently-associated output filehandle, and invokes any <b>TICKIT_EV_RESIZE</b> event handlers if the size has changed.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_get_size</b>, <b>tickit_term_set_size</b> and <b>tickit_term_refresh_size</b> return no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term_goto</b>(3), <b>tickit_term_bind_event</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
