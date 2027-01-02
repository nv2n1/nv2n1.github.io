---
title: "unibi_from_fd(3)"
name: "unibi_from_fd"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibi_from_fd/"
description: "unibi_from_fd – read a terminfo entry from a file descriptor"
---

<p>unibi_from_fd – read a terminfo entry from a file descriptor</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;unibilium.h&gt;
 
 unibi_term *unibi_from_fd(int fd);</code></pre><h2>DESCRIPTION</h2>
<p>This function reads up to 32768 bytes from <i>fd</i>, then calls &quot;unibi_from_mem&quot;.</p> <h2>RETURN VALUE</h2>
<p>See <b>unibi_from_mem</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>unibilium.h</b>(3), <b>unibi_from_mem</b>(3), <b>unibi_destroy</b>(3)</p>
