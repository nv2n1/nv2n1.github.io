---

title: "auparse_reset(3)"
name: "auparse_reset"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auparse_reset/"
description: "auparse_reset – reset audit parser instance"
---

<p>auparse_reset – reset audit parser instance</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;auparse.h&gt;</code></pre><p>int auparse_reset(auparse_state_t *au);"</p><h2>DESCRIPTION</h2>
<p>auparse_reset resets all internal cursors to the beginning. It closes files, descriptors, and frees memory buffers.</p>
 <h2>RETURN VALUE</h2>
<p>Returns -1 if an error occurs; otherwise, 0 for success.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-auparse_init/">auparse_init</a></b>(3), <b><a href="/docs/linux/man/3-auparse_destroy/">auparse_destroy</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
