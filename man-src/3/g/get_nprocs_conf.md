---

title: "get_nprocs_conf(3)"
name: "get_nprocs_conf"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_nprocs_conf/"
description: "get_nprocs, get_nprocs_conf – get number of processors"
---

<p>get_nprocs, get_nprocs_conf – get number of processors</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/sysinfo.h&gt;
int get_nprocs(void);
int get_nprocs_conf(void);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>get_nprocs_conf</b>() returns the number of processors configured by the operating system.</p>
<p>The function <b>get_nprocs</b>() returns the number of processors currently available in the system. This may be less than the number returned by <b>get_nprocs_conf</b>() because processors may be offline (e.g., on hotpluggable systems).</p> <h2>RETURN VALUE</h2>
<p>As given in DESCRIPTION.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>get_nprocs (), get_nprocs_conf ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>NOTES</h2>
<p>The current implementation of these functions is rather expensive, since they open and parse files in the <i>/sys</i> filesystem each time they are called.</p>
<p>The following <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3) calls make use of the functions documented on this page to return the same information.</p>

<pre>np = sysconf(_SC_NPROCESSORS_CONF);     /* processors configured */
np = sysconf(_SC_NPROCESSORS_ONLN);     /* processors available */
</pre><h2>EXAMPLES</h2>
<p>The following example shows how <b>get_nprocs</b>() and <b>get_nprocs_conf</b>() can be used.</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/sysinfo.h&gt;
int
main(void)
{
    printf(&quot;This system has %d processors configured and &quot;
            &quot;%d processors available.\n&quot;,
            get_nprocs_conf(), get_nprocs());
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nproc/">nproc</a></b>(1)</p>
