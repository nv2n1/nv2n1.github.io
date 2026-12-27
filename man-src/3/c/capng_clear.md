---
title: "capng_clear(3)"
name: "capng_clear"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_clear/"
description: "capng_clear – clear chosen capabilities set"
---

<p>capng_clear – clear chosen capabilities set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
void capng_clear(capng_select_t set);</code></pre><h2>DESCRIPTION</h2>
<p>capng_clear sets to 0 all bits in the selected POSIX capabilities set. The options are CAPNG_SELECT_CAPS for the traditional capabilities, CAPNG_SELECT_BOUNDS for the bounding set, CAPNG_SELECT_BOTH if clearing both is desired, CAPNG_SELECT_AMBIENT if only operating on the ambient capabilities, or CAPNG_SELECT_ALL if clearing all is desired.</p>
 <h2>RETURN VALUE</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
