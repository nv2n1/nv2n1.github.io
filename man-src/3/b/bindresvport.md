---

title: "bindresvport(3)"
name: "bindresvport"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bindresvport/"
description: "bindresvport – bind a socket to a privileged IP port"
---

<p>bindresvport – bind a socket to a privileged IP port</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netinet/in.h&gt;
int bindresvport(int sockfd, struct sockaddr_in *sin);</code></pre><h2>DESCRIPTION</h2>
<p><b>bindresvport</b>() is used to bind the socket referred to by the file descriptor <i>sockfd</i> to a privileged anonymous IP port, that is, a port number arbitrarily selected from the range 512 to 1023.</p>
<p>If the <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) performed by <b>bindresvport</b>() is successful, and <i>sin</i> is not NULL, then <i>sin-&gt;sin_port</i> returns the port number actually allocated.</p>
<p><i>sin</i> can be NULL, in which case <i>sin-&gt;sin_family</i> is implicitly taken to be <b>AF_INET</b>. However, in this case, <b>bindresvport</b>() has no way to return the port number actually allocated. (This information can later be obtained using <b><a href="/docs/linux/man/2-getsockname/">getsockname</a></b>(2).)</p> <h2>RETURN VALUE</h2>
<p><b>bindresvport</b>() returns 0 on success; otherwise -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>bindresvport</b>() can fail for any of the same reasons as <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2). In addition, the following errors may occur:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The calling process was not privileged (on Linux: the calling process did not have the <b>CAP_NET_BIND_SERVICE</b> capability in the user namespace governing its network namespace).</dd> 
<dt><b>EADDRINUSE</b></dt> 
<dd>All privileged ports are in use.</dd> 
<dt><b>EAFNOSUPPORT</b> (<b>EPFNOSUPPORT</b> in glibc 2.7 and earlier)</dt> 
<dd><i>sin</i> is not NULL and <i>sin-&gt;sin_family</i> is not <b>AF_INET</b>.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>bindresvport ()</td> <td>Thread safety</td> <td>glibc &gt;= 2.17: MT-Safe; . glibc &lt; 2.17: MT-Unsafe</td> </tr>
</table>
<p>The <b>bindresvport</b>() function uses a static variable that was not protected by a lock before glibc 2.17, rendering the function MT-Unsafe.</p> <h2>VERSIONS</h2>
<p>Present on the BSDs, Solaris, and many other systems.</p> <h2>NOTES</h2>
<p>Unlike some <b>bindresvport</b>() implementations, the glibc implementation ignores any value that the caller supplies in <i>sin-&gt;sin_port</i>.</p> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), <b><a href="/docs/linux/man/2-getsockname/">getsockname</a></b>(2)</p>
