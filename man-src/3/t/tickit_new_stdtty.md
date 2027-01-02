---
title: "tickit_new_stdtty(3)"
name: "tickit_new_stdtty"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_new_stdtty/"
description: "tickit_new_stdio – create a new toplevel Tickit instance"
---

<p>tickit_new_stdio – create a new toplevel Tickit instance</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
Tickit *tickit_new_stdio(void);
Tickit *tickit_new_stdtty(void);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_new_stdio</b>() creates a new toplevel Tickit instance whose terminal is attached to the standard input and output streams.</p>
<p><b>tickit_new_stdtty</b>() creates a new toplevel Tickit instance whose terminal is attached to the first terminal found among the standard input, output and error streams. This gives better results if the containing program is likely to be invoked with shell redirection on either input or output (e.g. similar to <i>less</i>).</p>
<p>The reference count of a newly-constructed toplevel instance will be one. This can be incremented or decremented using <b>tickit_ref</b>(3) and <b>tickit_unref</b>(3). When its reference count reaches zero it is destroyed.</p> <h2>RETURN VALUE</h2>
<p>If successful, <b>tickit_new_stdio</b>() and <b>tickit_new_stdtty</b>() return a pointer to the new instance.</p> <h2>SEE ALSO</h2>
<p><b>tickit</b>(7)</p>
