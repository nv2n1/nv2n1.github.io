---
title: "tickit_penattr_lookup(3)"
name: "tickit_penattr_lookup"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_penattr_lookup/"
description: "tickit_penattr_name – return the name of a pen attribute"
---

<p>tickit_penattr_name – return the name of a pen attribute</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
const char * tickit_penattr_name(TickitPenAttr attr);
TickitPenAttr tickit_penattr_lookup(const char * name);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_penattr_name</b>() returns the name of the given pen attribute. These names are the lowercase strings given in <b>tickit_pen</b>(7).</p>
<p><b>tickit_penattr_lookup</b>() returns the attribute constant for a given name. If the name is not recognised then -1 is returned.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_penattr_name</b>() returns a constant string pointer. <b>tickit_penattr_lookup</b>() returns an attribute constant or -1.</p> <h2>SEE ALSO</h2>
<p><b>tickit_pen</b>(7), <b>tickit</b>(7)</p>
