---

title: "auparse_destroy(3)"
name: "auparse_destroy"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auparse_destroy/"
description: "auparse_destroy – release instance of parser"
---

<p>auparse_destroy – release instance of parser</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;auparse.h&gt;</code></pre><p>void auparse_destroy(auparse_state_t *au);"</p><pre><code>void auparse_destroy_ext(auparse_state_t *au, auparse_destroy_what_t what);</code></pre><h2>DESCRIPTION</h2>
<p><b>auparse_destroy</b> frees all data structures and closes file descriptors.</p>
<p><b>auparse_destroy_ext</b> frees data structures based on what. What can be AUPARSE_DESTROY_ALL to release everything or AUPARSE_DESTROY_COMMON to release everything but the uid and gid lookup cache.</p>
 <h2>RETURN VALUE</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-auparse_init/">auparse_init</a></b>(3), <b><a href="/docs/linux/man/3-auparse_reset/">auparse_reset</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
