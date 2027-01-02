---
title: "tickit_term_scrollrect(3)"
name: "tickit_term_scrollrect"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_scrollrect/"
description: "tickit_term_scrollrect – scroll a region of the terminal"
---

<p>tickit_term_scrollrect – scroll a region of the terminal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
bool tickit_term_scrollrect(TickitTerm *tt, TickitRect rect,
    int downward, int rightward);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_scrollrect</b>() attempts to scroll a rectangular region of the terminal by a given offset, efficiently moving content within the display. Whether or not this is possible depends on the type of terminal and what region and offset were specified. This function returns a true value if this operation was successful. If it was not possible to perform the scroll, it will return false without modifying the terminal. In this situation, the application must fall back to re-drawing the affected region with new content.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_scrollrect</b>() returns a boolean indicating if the scrolling operation was successful.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term_goto</b>(3), <b>tickit_term_print</b>(3), <b>tickit_term_setpen</b>(3), <b>tickit_term_chpen</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
