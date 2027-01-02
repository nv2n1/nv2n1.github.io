---
title: "unibi_from_file(3)"
name: "unibi_from_file"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibi_from_file/"
description: "unibi_from_file – read a terminfo entry from a file"
---

<p>unibi_from_file – read a terminfo entry from a file</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;unibilium.h&gt;
 
 unibi_term *unibi_from_file(const char *file);</code></pre><h2>DESCRIPTION</h2>
<p>This function opens <i>file</i>, then calls &quot;unibi_from_fd&quot;.</p> <h2>RETURN VALUE</h2>
<p>See <b>unibi_from_fd</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>unibilium.h</b>(3), <b>unibi_from_fd</b>(3), <b>unibi_destroy</b>(3)</p>
