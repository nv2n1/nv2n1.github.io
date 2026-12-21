---
title: "rresvport_af(3)"
name: "rresvport_af"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rresvport_af/"
description: "rcmd, rresvport, iruserok, ruserok, rcmd_af, rresvport_af, iruserok_af, ruserok_af – routines for returning a stream to a remote command"
---

<p>rcmd, rresvport, iruserok, ruserok, rcmd_af, rresvport_af, iruserok_af, ruserok_af – routines for returning a stream to a remote command</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netdb.h&gt;    /* Or &lt;unistd.h&gt; on some systems */
int rcmd(char **restrict ahost, unsigned short inport,
            const char *restrict locuser,
            const char *restrict remuser,
            const char *restrict cmd, int *restrict fd2p);
int rresvport(int *port);
int iruserok(uint32_t raddr, int superuser,
            const char *ruser, const char *luser);
int ruserok(const char *rhost, int superuser,
            const char *ruser, const char *luser);
int rcmd_af(char **restrict ahost, unsigned short inport,
            const char *restrict locuser,
            const char *restrict remuser,
            const char *restrict cmd, int *restrict fd2p,
            sa_family_t af);
int rresvport_af(int *port, sa_family_t af);
int iruserok_af(const void *restrict raddr, int superuser,
            const char *restrict ruser, const char *restrict luser,
            sa_family_t af);
int ruserok_af(const char *rhost, int superuser,
            const char *ruser, const char *luser,
            sa_family_t af);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>rcmd(), rcmd_af(), rresvport(), rresvport_af(), iruserok(), iruserok_af(), ruserok(), ruserok_af():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rcmd</b>() function is used by the superuser to execute a command on a remote machine using an authentication scheme based on privileged port numbers. The <b>rresvport</b>() function returns a file descriptor to a socket with an address in the privileged port space. The <b>iruserok</b>() and <b>ruserok</b>() functions are used by servers to authenticate clients requesting service with <b>rcmd</b>(). All four functions are used by the <b>rshd</b>(8) server (among others).</p> <h3>rcmd()</h3>
<p>The <b>rcmd</b>() function looks up the host <i>*ahost</i> using <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3), returning -1 if the host does not exist. Otherwise, <i>*ahost</i> is set to the standard name of the host and a connection is established to a server residing at the well-known Internet port <i>inport</i>.</p>
<p>If the connection succeeds, a socket in the Internet domain of type <b>SOCK_STREAM</b> is returned to the caller, and given to the remote command as <i>stdin</i> and <i>stdout</i>. If <i>fd2p</i> is nonzero, then an auxiliary channel to a control process will be set up, and a file descriptor for it will be placed in <i>*fd2p</i>. The control process will return diagnostic output from the command (unit 2) on this channel, and will also accept bytes on this channel as being UNIX signal numbers, to be forwarded to the process group of the command. If <i>fd2p</i> is 0, then the <i>stderr</i> (unit 2 of the remote command) will be made the same as the <i>stdout</i> and no provision is made for sending arbitrary signals to the remote process, although you may be able to get its attention by using out-of-band data.</p>
<p>The protocol is described in detail in <b>rshd</b>(8).</p> <h3>rresvport()</h3>
<p>The <b>rresvport</b>() function is used to obtain a socket with a privileged port bound to it. This socket is suitable for use by <b>rcmd</b>() and several other functions. Privileged ports are those in the range 0 to 1023. Only a privileged process (on Linux, a process that has the <b>CAP_NET_BIND_SERVICE</b> capability in the user namespace governing its network namespace) is allowed to bind to a privileged port. In the glibc implementation, this function restricts its search to the ports from 512 to 1023. The <i>port</i> argument is value-result: the value it supplies to the call is used as the starting point for a circular search of the port range; on (successful) return, it contains the port number that was bound to.</p> <h3>iruserok() and ruserok()</h3>
<p>The <b>iruserok</b>() and <b>ruserok</b>() functions take a remote host's IP address or name, respectively, two usernames and a flag indicating whether the local user's name is that of the superuser. Then, if the user is <i>not</i> the superuser, it checks the <i>/etc/hosts.equiv</i> file. If that lookup is not done, or is unsuccessful, the <i>.rhosts</i> in the local user's home directory is checked to see if the request for service is allowed.</p>
<p>If this file does not exist, is not a regular file, is owned by anyone other than the user or the superuser, is writable by anyone other than the owner, or is hardlinked anywhere, the check automatically fails. Zero is returned if the machine name is listed in the <i>hosts.equiv</i> file, or the host and remote username are found in the <i>.rhosts</i> file; otherwise, <b>iruserok</b>() and <b>ruserok</b>() return -1. If the local domain (as obtained from <b><a href="/docs/linux/man/2-gethostname/">gethostname</a></b>(2)) is the same as the remote domain, only the machine name need be specified.</p>
<p>If the IP address of the remote host is known, <b>iruserok</b>() should be used in preference to <b>ruserok</b>(), as it does not require trusting the DNS server for the remote host's domain.</p> <h3>*_af() variants</h3>
<p>All of the functions described above work with IPv4 (<b>AF_INET</b>) sockets. The &quot;_af&quot; variants take an extra argument that allows the socket address family to be specified. For these functions, the <i>af</i> argument can be specified as <b>AF_INET</b> or <b>AF_INET6</b>. In addition, <b>rcmd_af</b>() supports the use of <b>AF_UNSPEC</b>.</p> <h2>RETURN VALUE</h2>
<p>The <b>rcmd</b>() function returns a valid socket descriptor on success. It returns -1 on error and prints a diagnostic message on the standard error.</p>
<p>The <b>rresvport</b>() function returns a valid, bound socket descriptor on success. On failure, it returns -1 and sets <i>errno</i> to indicate the error. The error code <b>EAGAIN</b> is overloaded to mean: &quot;All network ports in use&quot;.</p>
<p>For information on the return from <b>ruserok</b>() and <b>iruserok</b>(), see above.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>rcmd (), rcmd_af ()</td> <td>Thread safety</td> <td>MT-Unsafe</td> </tr> <tr> <td>rresvport (), rresvport_af ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr> <tr> <td>iruserok (), ruserok (), iruserok_af (), ruserok_af ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>iruserok_af</b>()</dt> 
 
<dt><b>rcmd_af</b>()</dt> 
 
<dt><b>rresvport_af</b>()</dt> 
 
<dt><b>ruserok_af</b>()</dt> 
<dd>glibc 2.2.</dd>
</dl>
<p>Solaris, 4.2BSD. The &quot;_af&quot; variants are more recent additions, and are not present on as wide a range of systems.</p> <h2>BUGS</h2>
<p><b>iruserok</b>() and <b>iruserok_af</b>() are declared in glibc headers only since glibc 2.12.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rlogin/">rlogin</a></b>(1), <b><a href="/docs/linux/man/1-rsh/">rsh</a></b>(1), <b><a href="/docs/linux/man/3-rexec/">rexec</a></b>(3), <b>rexecd</b>(8), <b>rlogind</b>(8), <b>rshd</b>(8)</p>
