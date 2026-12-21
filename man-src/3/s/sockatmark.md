---
title: "sockatmark(3)"
name: "sockatmark"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sockatmark/"
description: "sockatmark – determine whether socket is at out-of-band mark"
---

<p>sockatmark – determine whether socket is at out-of-band mark</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int sockatmark(int sockfd);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>sockatmark():</p><pre><code>    _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p><b>sockatmark</b>() returns a value indicating whether or not the socket referred to by the file descriptor <i>sockfd</i> is at the out-of-band mark. If the socket is at the mark, then 1 is returned; if the socket is not at the mark, 0 is returned. This function does not remove the out-of-band mark.</p> <h2>RETURN VALUE</h2>
<p>A successful call to <b>sockatmark</b>() returns 1 if the socket is at the out-of-band mark, or 0 if it is not. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>sockfd</i> is not a valid file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>sockfd</i> is not a file descriptor to which <b>sockatmark</b>() can be applied.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sockatmark ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.2.4. POSIX.1-2001.</p> <h2>NOTES</h2>
<p>If <b>sockatmark</b>() returns 1, then the out-of-band data can be read using the <b>MSG_OOB</b> flag of <b><a href="/docs/linux/man/2-recv/">recv</a></b>(2).</p>
<p>Out-of-band data is supported only on some stream socket protocols.</p>
<p><b>sockatmark</b>() can safely be called from a handler for the <b>SIGURG</b> signal.</p>
<p><b>sockatmark</b>() is implemented using the <b>SIOCATMARK</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operation.</p> <h2>BUGS</h2>
<p>Prior to glibc 2.4, <b>sockatmark</b>() did not work.</p> <h2>EXAMPLES</h2>
<p>The following code can be used after receipt of a <b>SIGURG</b> signal to read (and discard) all data up to the mark, and then read the byte of data at the mark:</p>

<pre>    char buf[BUF_LEN];
    char oobdata;
    int atmark, s;
    for (;;) {
        atmark = sockatmark(sockfd);
        if (atmark == -1) {
            perror(&quot;sockatmark&quot;);
            break;
        }
        if (atmark)
            break;
        s = read(sockfd, buf, BUF_LEN);
        if (s == -1)
            perror(&quot;read&quot;);
        if (s &lt;= 0)
            break;
    }
    if (atmark == 1) {
        if (recv(sockfd, &amp;oobdata, 1, MSG_OOB) == -1) {
            perror(&quot;recv&quot;);
            ...
        }
    }
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-recv/">recv</a></b>(2), <b><a href="/docs/linux/man/2-send/">send</a></b>(2), <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7)</p>
