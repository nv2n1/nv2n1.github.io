---
title: "pthread_equal(3)"
name: "pthread_equal"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_equal/"
description: "pthread_equal – compare thread IDs"
---

<p>pthread_equal – compare thread IDs</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_equal(pthread_t t1, pthread_t t2);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_equal</b>() function compares two thread identifiers.</p> <h2>RETURN VALUE</h2>
<p>If the two thread IDs are equal, <b>pthread_equal</b>() returns a nonzero value; otherwise, it returns 0.</p> <h2>ERRORS</h2>
<p>This function always succeeds.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_equal ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>The <b>pthread_equal</b>() function is necessary because thread IDs should be considered opaque: there is no portable way for applications to directly compare two <i>pthread_t</i> values.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), <b><a href="/docs/linux/man/3-pthread_self/">pthread_self</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
