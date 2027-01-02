---
title: "tickit_penattr_type(3)"
name: "tickit_penattr_type"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_penattr_type/"
description: "tickit_penattr_type – return the type of a pen attribute"
---

<p>tickit_penattr_type – return the type of a pen attribute</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitPenAttrType tickit_penattr_type(TickitPenAttr attr);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_penattr_type</b>() returns the type of the given pen attribute, as one of the constants <b>TICKIT_PENTYPE_BOOL</b>, <b>TICKIT_PENTYPE_INT</b> or <b>TICKIT_PENTYPE_COLOUR</b>.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_penattr_type</b>() returns a pen attribute type value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_pen</b>(7), <b>tickit</b>(7)</p>
