---
title: "unibi_dummy(3)"
name: "unibi_dummy"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibi_dummy/"
description: "unibi_dummy – construct a dummy terminal object"
---

<p>unibi_dummy – construct a dummy terminal object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;unibilium.h&gt;
 
 unibi_term *unibi_dummy(void);</code></pre><h2>DESCRIPTION</h2>
<p>If you want to create a terminfo entry from scratch, use this function to create a dummy &quot;unibi_term&quot;. Set its capabilities with the various &quot;unibi_set_*&quot; functions, get the terminfo representation with &quot;unibi_dump&quot;, and free it with &quot;unibi_destroy&quot;.</p> <h2>SEE ALSO</h2>
<p><b>unibilium.h</b>(3), <b>unibi_dump</b>(3), <b>unibi_destroy</b>(3), <b>unibi_from_mem</b>(3)</p>
