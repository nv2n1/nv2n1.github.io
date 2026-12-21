---
title: "rewinddir(3)"
name: "rewinddir"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rewinddir/"
description: "rewinddir – reset directory stream"
---

<p>rewinddir – reset directory stream</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;dirent.h&gt;
void rewinddir(DIR *dirp);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rewinddir</b>() function resets the position of the directory stream <i>dirp</i> to the beginning of the directory.</p> <h2>RETURN VALUE</h2>
<p>The <b>rewinddir</b>() function returns no value.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>rewinddir ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-closedir/">closedir</a></b>(3), <b>opendir</b>(3), <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3), <b><a href="/docs/linux/man/3-scandir/">scandir</a></b>(3), <b><a href="/docs/linux/man/3-seekdir/">seekdir</a></b>(3), <b><a href="/docs/linux/man/3-telldir/">telldir</a></b>(3)</p>
