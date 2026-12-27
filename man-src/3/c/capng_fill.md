---
title: "capng_fill(3)"
name: "capng_fill"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_fill/"
description: "capng_fill – fill chosen capabilities set"
---

<p>capng_fill – fill chosen capabilities set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
void capng_fill(capng_select_t set);</code></pre><h2>DESCRIPTION</h2>
<p>capng_fill sets all bits to a 1 in the selected POSIX capabilities set. The options are CAPNG_SELECT_CAPS for the traditional capabilities, CAPNG_SELECT_BOUNDS for the bounding set, CAPNG_SELECT_BOTH if filling both is desired, CAPNG_SELECT_AMBIENT if only operating on the ambient capabilities, or CAPNG_SELECT_ALL if filling all is desired.</p>
 <h2>RETURN VALUE</h2>
<p>None.</p>
 <h2>NOTES</h2>
<p>During capng_apply, bits in the bounding set can only be dropped. You cannot set them.</p>
 <h2>SEE ALSO</h2>
<p><b>capng_apply</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
