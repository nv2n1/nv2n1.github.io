---

title: "fcloseall(3)"
name: "fcloseall"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcloseall/"
description: "fcloseall – close all open streams"
---

<p>fcloseall – close all open streams</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;stdio.h&gt;
int fcloseall(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fcloseall</b>() function closes all of the calling process's open streams. Buffered output for each stream is written before it is closed (as for <b><a href="/docs/linux/man/3-fflush/">fflush</a></b>(3)); buffered input is discarded.</p>
<p>The standard streams, <i>stdin</i>, <i>stdout</i>, and <i>stderr</i> are also closed.</p> <h2>RETURN VALUE</h2>
<p>This function returns 0 if all files were successfully closed; on error, <b>EOF</b> is returned.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fcloseall ()</td> <td>Thread safety</td> <td>MT-Unsafe race:streams</td> </tr>
</table>
<p>The <b>fcloseall</b>() function does not lock the streams, so it is not thread-safe.</p> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-close/">close</a></b>(2), <b><a href="/docs/linux/man/3-fclose/">fclose</a></b>(3), <b><a href="/docs/linux/man/3-fflush/">fflush</a></b>(3), <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3), <b><a href="/docs/linux/man/3-setbuf/">setbuf</a></b>(3)</p>
