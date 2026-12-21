---

title: "bcmp(3)"
name: "bcmp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bcmp/"
description: "bcmp – byte compare"
---

<p>bcmp – byte compare</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;strings.h&gt;
[[deprecated]] int bcmp(size_t n;
                        const void s1[n], const void s2[n], size_t n);</code></pre><h2>DESCRIPTION</h2>
<p><b>bcmp</b>() is identical to <b><a href="/docs/linux/man/3-memcmp/">memcmp</a></b>(3); use the latter instead.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.3BSD. Marked as LEGACY in POSIX.1-2001; removed in POSIX.1-2008.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-memcmp/">memcmp</a></b>(3)</p>
