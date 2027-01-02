---
title: "unibi_from_env(3)"
name: "unibi_from_env"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibi_from_env/"
description: "unibi_from_env – read the terminfo entry specified by TERM"
---

<p>unibi_from_env – read the terminfo entry specified by TERM</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;unibilium.h&gt;
 
 unibi_term *unibi_from_env(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function calls &quot;unibi_from_term&quot; with the value of the environment variable &quot;TERM&quot;.</p> <h2>RETURN VALUE</h2>
<p>See <b>unibi_from_term</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>unibilium.h</b>(3), <b>unibi_from_term</b>(3), <b>unibi_destroy</b>(3)</p>
