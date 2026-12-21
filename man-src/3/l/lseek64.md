---

title: "lseek64(3)"
name: "lseek64"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lseek64/"
description: "lseek64 – reposition 64-bit read/write file offset"
---

<p>lseek64 – reposition 64-bit read/write file offset</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _LARGEFILE64_SOURCE     /* See feature_test_macros(7) */
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
[[deprecated]] off64_t lseek64(int fd, off64_t offset, int whence);</code></pre><h2>DESCRIPTION</h2>
<p>This function is equivalent to <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2) if one compiles with</p>

<pre>#define _FILE_OFFSET_BITS 64
</pre><p>Use <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2) instead.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>lseek64 ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>HISTORY</h2>
<p>glibc 2.1.</p>
<p><b>lseek64</b>() is one of the functions that was specified in the Large File Summit (LFS) specification that was completed in 1996. The purpose of the specification was to provide transitional support that allowed applications on 32-bit systems to access files whose size exceeds that which can be represented with a 32-bit <i>off_t</i> type.</p> <h2>SEE ALSO</h2>
<p><b>_llseek</b>(2), <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2)</p>
