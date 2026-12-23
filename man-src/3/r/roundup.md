---
title: "roundup(3)"
name: "roundup"
section: "3"
letter: "r"
url: "/docs/linux/man/3-roundup/"
description: "roundup – round up in steps"
---

<p>roundup – round up in steps</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
roundup(x, step);</code></pre><h2>DESCRIPTION</h2>
<p>This macro rounds <i>x</i> to the nearest multiple of <i>step</i> that is not less than <i>x</i>.</p>
<p>It is typically used for rounding up a pointer to align it or increasing a buffer to be allocated.</p>
<p>This API is not designed to be generic, and doesn't work in some cases that are not important for the typical use cases described above. See CAVEATS.</p> <h2>RETURN VALUE</h2>
<p>This macro returns the rounded value.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>CAVEATS</h2>
<p>The arguments may be evaluated more than once.</p>
<p><i>x</i> should be nonnegative, and <i>step</i> should be positive.</p>
<p>If <i>x + step</i> would overflow or wrap around, the behavior is undefined.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ceil/">ceil</a></b>(3), <b><a href="/docs/linux/man/3-floor/">floor</a></b>(3), <b><a href="/docs/linux/man/3-lrint/">lrint</a></b>(3), <b><a href="/docs/linux/man/3-rint/">rint</a></b>(3), <b><a href="/docs/linux/man/3-lround/">lround</a></b>(3), <b><a href="/docs/linux/man/3-round/">round</a></b>(3)</p>
