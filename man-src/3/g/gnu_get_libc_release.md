---

title: "gnu_get_libc_release(3)"
name: "gnu_get_libc_release"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnu_get_libc_release/"
description: "gnu_get_libc_version, gnu_get_libc_release – get glibc version and release"
---

<p>gnu_get_libc_version, gnu_get_libc_release – get glibc version and release</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnu/libc-version.h&gt;
const char *gnu_get_libc_version(void);
const char *gnu_get_libc_release(void);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>gnu_get_libc_version</b>() returns a string that identifies the glibc version available on the system.</p>
<p>The function <b>gnu_get_libc_release</b>() returns a string indicating the release status of the glibc version available on the system. This will be a string such as <i>stable</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gnu_get_libc_version (), gnu_get_libc_release ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.1.</p> <h2>EXAMPLES</h2>
<p>When run, the program below will produce output such as the following:</p>

<pre>$<b> ./a.out</b>
GNU libc version: 2.8
GNU libc release: stable
</pre><h3>Program source</h3>

<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;gnu/libc-version.h&gt;
int
main(void)
{
    printf(&quot;GNU libc version: %s\n&quot;, gnu_get_libc_version());
    printf(&quot;GNU libc release: %s\n&quot;, gnu_get_libc_release());
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b>confstr</b>(3)</p>
