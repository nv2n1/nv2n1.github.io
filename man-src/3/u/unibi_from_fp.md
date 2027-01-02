---
title: "unibi_from_fp(3)"
name: "unibi_from_fp"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibi_from_fp/"
description: "unibi_from_fp – read a terminfo entry from a FILE *"
---

<p>unibi_from_fp – read a terminfo entry from a FILE *</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;unibilium.h&gt;
 
 unibi_term *unibi_from_fp(FILE *fp);</code></pre><h2>DESCRIPTION</h2>
<p>This function reads up to 32768 bytes from <i>fp</i>, then calls &quot;unibi_from_mem&quot;.</p> <h2>RETURN VALUE</h2>
<p>See <b>unibi_from_mem</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>unibilium.h</b>(3), <b>unibi_from_mem</b>(3), <b>unibi_destroy</b>(3)</p>
