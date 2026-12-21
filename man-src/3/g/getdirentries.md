---

title: "getdirentries(3)"
name: "getdirentries"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdirentries/"
description: "getdirentries – get directory entries in a filesystem-independent format"
---

<p>getdirentries – get directory entries in a filesystem-independent format</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;dirent.h&gt;
ssize_t getdirentries(size_t size;
                      int fd, char buf[restrict size], size_t size,
                      off_t *restrict basep);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getdirentries():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>Read directory entries from the directory specified by <i>fd</i> into <i>buf</i>. At most <i>size</i> bytes are read. Reading starts at offset <i>*basep</i>, and <i>*basep</i> is updated with the new position after reading.</p> <h2>RETURN VALUE</h2>
<p><b>getdirentries</b>() returns the number of bytes read or zero when at the end of the directory. If an error occurs, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>See the Linux library source code for details.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getdirentries ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>NOTES</h2>
<p>Use <b>opendir</b>(3) and <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3) instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2)</p>
