---

title: "if_freenameindex(3)"
name: "if_freenameindex"
section: "3"
letter: "i"
url: "/docs/linux/man/3-if_freenameindex/"
description: "if_nameindex, if_freenameindex – get network interface names and indexes"
---

<p>if_nameindex, if_freenameindex – get network interface names and indexes</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;net/if.h&gt;
struct if_nameindex *if_nameindex(void);
void if_freenameindex(struct if_nameindex *ptr);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>if_nameindex</b>() function returns an array of <i>if_nameindex</i> structures, each containing information about one of the network interfaces on the local system. The <i>if_nameindex</i> structure contains at least the following entries:</p>

<pre>unsigned int if_index;  /* Index of interface (1, 2, ...) */
char        *if_name;   /* Null-terminated name (&quot;eth0&quot;, etc.) */
</pre><p>The <i>if_index</i> field contains the interface index. The <i>if_name</i> field points to the null-terminated interface name. The end of the array is indicated by entry with <i>if_index</i> set to zero and <i>if_name</i> set to NULL.</p>
<p>The data structure returned by <b>if_nameindex</b>() is dynamically allocated and should be freed using <b>if_freenameindex</b>() when no longer needed.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>if_nameindex</b>() returns pointer to the array; on error, NULL is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>if_nameindex</b>() may fail and set <i>errno</i> if:</p>
<dl> 
<dt><b>ENOBUFS</b></dt> 
<dd>Insufficient resources available.</dd>
</dl>
<p><b>if_nameindex</b>() may also fail for any of the errors specified for <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-getsockname/">getsockname</a></b>(2), <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2), <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2), or <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>if_nameindex (), if_freenameindex ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008, RFC 3493.</p> <h2>HISTORY</h2>
<p>glibc 2.1. POSIX.1-2001. BSDi.</p>
<p>Before glibc 2.3.4, the implementation supported only interfaces with IPv4 addresses. Support of interfaces that don't have IPv4 addresses is available only on kernels that support netlink.</p> <h2>EXAMPLES</h2>
<p>The program below demonstrates the use of the functions described on this page. An example of the output this program might produce is the following:</p>

<pre>$<b> ./a.out</b>;
1: lo
2: wlan0
3: em1
</pre><h3>Program source</h3>
<pre>#include &lt;net/if.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
int
main(void)
{
    struct if_nameindex *if_ni, *i;
    if_ni = if_nameindex();
    if (if_ni == NULL) {
        perror(&quot;if_nameindex&quot;);
        exit(EXIT_FAILURE);
    }
    for (i = if_ni; !(i-&gt;if_index == 0 &amp;&amp; i-&gt;if_name == NULL); i++)
        printf(&quot;%u: %s\n&quot;, i-&gt;if_index, i-&gt;if_name);
    if_freenameindex(if_ni);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/3-getifaddrs/">getifaddrs</a></b>(3), <b><a href="/docs/linux/man/3-if_indextoname/">if_indextoname</a></b>(3), <b><a href="/docs/linux/man/3-if_nametoindex/">if_nametoindex</a></b>(3), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8)</p>
