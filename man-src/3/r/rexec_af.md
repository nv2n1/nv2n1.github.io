---
title: "rexec_af(3)"
name: "rexec_af"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rexec_af/"
description: "rexec, rexec_af – return stream to a remote command"
---

<p>rexec, rexec_af – return stream to a remote command</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netdb.h&gt;
[[deprecated]]
int rexec(char **restrict ahost, int inport,
          const char *restrict user, const char *restrict passwd,
          const char *restrict cmd, int *restrict fd2p);
[[deprecated]]
int rexec_af(char **restrict ahost, int inport,
          const char *restrict user, const char *restrict passwd,
          const char *restrict cmd, int *restrict fd2p,
          sa_family_t af);</code></pre><p>rexec(), rexec_af():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    In glibc up to and including 2.19:
        _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>This interface is obsoleted by <b><a href="/docs/linux/man/3-rcmd/">rcmd</a></b>(3).</p>
<p>The <b>rexec</b>() function looks up the host <i>*ahost</i> using <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3), returning -1 if the host does not exist. Otherwise, <i>*ahost</i> is set to the standard name of the host. If a username and password are both specified, then these are used to authenticate to the foreign host; otherwise, the environment and then the <i>.netrc</i> file in user's home directory are searched for appropriate information. If all this fails, the user is prompted for the information.</p>
<p>The port <i>inport</i> specifies which well-known DARPA Internet port to use for the connection; the call <i>getservbyname(&quot;exec&quot;, &quot;tcp&quot;)</i> (see <b><a href="/docs/linux/man/3-getservent/">getservent</a></b>(3)) will return a pointer to a structure that contains the necessary port. The protocol for connection is described in detail in <b>rexecd</b>(8).</p>
<p>If the connection succeeds, a socket in the Internet domain of type <b>SOCK_STREAM</b> is returned to the caller, and given to the remote command as <i>stdin</i> and <i>stdout</i>. If <i>fd2p</i> is nonzero, then an auxiliary channel to a control process will be setup, and a file descriptor for it will be placed in <i>*fd2p</i>. The control process will return diagnostic output from the command (unit 2) on this channel, and will also accept bytes on this channel as being UNIX signal numbers, to be forwarded to the process group of the command. The diagnostic information returned does not include remote authorization failure, as the secondary connection is set up after authorization has been verified. If <i>fd2p</i> is 0, then the <i>stderr</i> (unit 2 of the remote command) will be made the same as the <i>stdout</i> and no provision is made for sending arbitrary signals to the remote process, although you may be able to get its attention by using out-of-band data.</p> <h3>rexec_af()</h3>
<p>The <b>rexec</b>() function works over IPv4 (<b>AF_INET</b>). By contrast, the <b>rexec_af</b>() function provides an extra argument, <i>af</i>, that allows the caller to select the protocol. This argument can be specified as <b>AF_INET</b>, <b>AF_INET6</b>, or <b>AF_UNSPEC</b> (to allow the implementation to select the protocol).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>rexec (), rexec_af ()</td> <td>Thread safety</td> <td>MT-Unsafe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>rexec</b>()</dt> 
<dd>4.2BSD, BSD, Solaris.</dd> 
<dt><b>rexec_af</b>()</dt> 
<dd>glibc 2.2.</dd>
</dl> <h2>BUGS</h2>
<p>The <b>rexec</b>() function sends the unencrypted password across the network.</p>
<p>The underlying service is considered a big security hole, and therefore, not enabled on many sites; see <b>rexecd</b>(8) for explanations.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-rcmd/">rcmd</a></b>(3), <b>rexecd</b>(8)</p>
