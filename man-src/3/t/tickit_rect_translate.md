---
title: "tickit_rect_translate(3)"
name: "tickit_rect_translate"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_rect_translate/"
description: "tickit_rect_translate – move the area of a rectangle"
---

<p>tickit_rect_translate – move the area of a rectangle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_rect_translate(TickitRect *rect, int downward, int rightward);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_rect_translate</b>() adds to both the <i>top</i> and <i>left</i> members of the given rectangle.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_rect_translate</b>() returns nothing.</p> <h2>SEE ALSO</h2>
<p><b>tickit_rect_init_sized</b>(3), <b>tickit_rect_init_bounded</b>(3), <b>tickit_rect</b>(7), <b>tickit</b>(7)</p>
