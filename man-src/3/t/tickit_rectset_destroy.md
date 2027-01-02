---
title: "tickit_rectset_destroy(3)"
name: "tickit_rectset_destroy"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_rectset_destroy/"
description: "tickit_rectset_new, tickit_rectset_destroy – create or destroy a rectangle set"
---

<p>tickit_rectset_new, tickit_rectset_destroy – create or destroy a rectangle set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitRectSet *tickit_rectset_new(void);
void tickit_rectset_destroy(TickitRectSet *trs);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_rectset_new</b>() creates a new <b>TickitRectSet</b> instance. It will be initially empty, containing no regions.</p>
<p><b>tickit_rectset_destroy</b>() destroys the given instances and releases any resources controlled by it.</p> <h2>RETURN VALUE</h2>
<p>If successful, <b>tickit_rectset_new</b>() returns a pointer to the new instance. On failure, <b>NULL</b> is returned with <i>errno</i> set to indicate the failure. <b>tickit_rectset_destroy</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_rectset_add</b>(3), <b>tickit_rectset_subtract</b>(3), <b>tickit_rectset_rects</b>(3), <b>tickit_rectset_get_rects</b>(3), <b>tickit_rectset</b>(7), <b>tickit</b>(7)</p>
