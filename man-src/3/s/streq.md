---
title: "streq(3)"
name: "streq"
section: "3"
letter: "s"
url: "/docs/linux/man/3-streq/"
description: "streq – strings equal"
---

<p>streq – strings equal</p> <h2>LIBRARY</h2>
<p>gnulib - The GNU Portability Library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
bool streq(const char *s1, const char *s2);</code></pre><h2>DESCRIPTION</h2>
<p><b>streq</b>() determines whether the strings <i>s1</i> and <i>s2</i> are equal, as if by calling <b><a href="/docs/linux/man/3-memeq/">memeq</a></b>(3).</p>
<p>It is equivalent to both of the following expressions:</p>

<pre>strcmp(s1, s2) == 0
memeq(s1, s2, MIN(strlen(s1),strlen(s2))+1)
</pre><h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/3-memeq/">memeq</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>streq ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>gnulib 202601.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-string/">string</a></b>(3)</p>
