---

title: "if_nametoindex(3)"
name: "if_nametoindex"
section: "3"
letter: "i"
url: "/docs/linux/man/3-if_nametoindex/"
description: "if_nametoindex, if_indextoname – mappings between network interface names and indexes"
---

<p>if_nametoindex, if_indextoname – mappings between network interface names and indexes</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;net/if.h&gt;
unsigned int if_nametoindex(const char *ifname);
char *if_indextoname(unsigned int ifindex, char *ifname);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>if_nametoindex</b>() function returns the index of the network interface corresponding to the name <i>ifname</i>.</p>
<p>The <b>if_indextoname</b>() function returns the name of the network interface corresponding to the interface index <i>ifindex</i>. The name is placed in the buffer pointed to by <i>ifname</i>. The buffer must allow for the storage of at least <b>IF_NAMESIZE</b> bytes.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>if_nametoindex</b>() returns the index number of the network interface; on error, 0 is returned and <i>errno</i> is set to indicate the error.</p>
<p>On success, <b>if_indextoname</b>() returns <i>ifname</i>; on error, NULL is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>if_nametoindex</b>() may fail and set <i>errno</i> if:</p>
<dl> 
<dt><b>ENODEV</b></dt> 
<dd>No interface found with given name.</dd>
</dl>
<p><b>if_indextoname</b>() may fail and set <i>errno</i> if:</p>
<dl> 
<dt><b>ENXIO</b></dt> 
<dd>No interface found for the index.</dd>
</dl>
<p><b>if_nametoindex</b>() and <b>if_indextoname</b>() may also fail for any of the errors specified for <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2) or <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>if_nametoindex (), if_indextoname ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008, RFC 3493.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001. BSDi.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getifaddrs/">getifaddrs</a></b>(3), <b><a href="/docs/linux/man/3-if_nameindex/">if_nameindex</a></b>(3), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8)</p>
