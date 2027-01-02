---
title: "tickit_stringpos_zero(3)"
name: "tickit_stringpos_zero"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_stringpos_zero/"
description: "tickit_stringpos_zero – clear the fields of a string position counter"
---

<p>tickit_stringpos_zero – clear the fields of a string position counter</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_stringpos_zero(TickitStringPos *pos);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_stringpos_zero</b>() sets the four counter fields of <i>pos</i> to zero. This operation is done implicitly by <b>tickit_utf8_count</b>(3), but this function may be useful to initialise a counter to zeros before entering a loop, and using <b>tickit_utf8_countmore</b>(3) for every iteration.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_stringpos_zero</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_utf8_count</b>(3), <b>tickit_stringpos_limit_bytes</b>(3), <b>tickit</b>(7)</p>
