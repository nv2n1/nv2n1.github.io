---
title: "ec_init(3)"
name: "ec_init"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_init/"
description: "ec_init – Initialize ecoli library."
---

<p>ec_init – Initialize ecoli library.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/init.h&gt;
int ec_init(
    void  
);</code></pre><h2>DESCRIPTION</h2>
<p>Must be called before any other function from libecoli.</p> <h2>RETURN VALUE</h2>
<p>0 on success, -1 on error (errno is set).</p> <h2>SEE ALSO</h2>
<p><i>ec_exit</i>(3), <i>ec_init_register</i>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
