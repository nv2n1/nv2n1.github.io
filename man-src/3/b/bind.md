---
title: "bind(3)"
name: "bind"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bind/"
description: "bind – bind a name to a socket"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>bind – bind a name to a socket</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int bind(int socket, const struct sockaddr *address,
    socklen_t address_len);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>bind</i>() function shall assign a local socket address <i>address</i> to a socket identified by descriptor <i>socket</i> that has no local socket address assigned. Sockets created with the <i>socket</i>() function are initially unnamed; they are identified only by their address family.</p>
<p>The <i>bind</i>() function takes the following arguments:</p>
<dl> 
<dt><i>socket</i></dt> 
<dd>Specifies the file descriptor of the socket to be bound.</dd> 
<dt><i>address</i></dt> 
<dd>Points to a <b>sockaddr</b> structure containing the address to be bound to the socket. The length and format of the address depend on the address family of the socket.</dd> 
<dt><i>address_len</i></dt> 
<dd>Specifies the length of the <b>sockaddr</b> structure pointed to by the <i>address</i> argument.</dd>
</dl>
<p>The socket specified by <i>socket</i> may require the process to have appropriate privileges to use the <i>bind</i>() function.</p>
<p>If the address family of the socket is AF_UNIX and the pathname in <i>address</i> names a symbolic link, <i>bind</i>() shall fail and set <i>errno</i> to <b>[EADDRINUSE]</b>.</p>
<p>If the socket address cannot be assigned immediately and O_NONBLOCK is set for the file descriptor for the socket, <i>bind</i>() shall fail and set <i>errno</i> to <b>[EINPROGRESS]</b>, but the assignment request shall not be aborted, and the assignment shall be completed asynchronously. Subsequent calls to <i>bind</i>() for the same socket, before the assignment is completed, shall fail and set <i>errno</i> to <b>[EALREADY]</b>.</p>
<p>When the assignment has been performed asynchronously, <i>pselect</i>(), <i>select</i>(), and <i>poll</i>() shall indicate that the file descriptor for the socket is ready for reading and writing.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>bind</i>() shall return 0; otherwise, -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>bind</i>() function shall fail if:</p>
<dl> 
<dt><b>EADDRINUSE</b></dt> 
<dd>The specified address is already in use.</dd> 
<dt><b>EADDRNOTAVAIL</b></dt> 
<dd>The specified address is not available from the local machine.</dd> 
<dt><b>EAFNOSUPPORT</b></dt> 
<dd>The specified address is not a valid address for the address family of the specified socket.</dd> 
<dt><b>EALREADY</b></dt> 
<dd>An assignment request is already in progress for the specified socket.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The <i>socket</i> argument is not a valid file descriptor.</dd> 
<dt><b>EINPROGRESS</b></dt> 
<dd>O_NONBLOCK is set for the file descriptor for the socket and the assignment cannot be immediately performed; the assignment shall be performed asynchronously.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The socket is already bound to an address, and the protocol does not support binding to a new address; or the socket has been shut down.</dd> 
<dt><b>ENOBUFS</b></dt> 
<dd>Insufficient resources were available to complete the call.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>The <i>socket</i> argument does not refer to a socket.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The socket type of the specified socket does not support binding to an address.</dd>
</dl>
<p>If the address family of the socket is AF_UNIX, then <i>bind</i>() shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>A component of the path prefix denies search permission, or the requested name requires writing in a directory with a mode that denies write permission.</dd> 
<dt><b>EDESTADDRREQ</b> or <b>EISDIR</b></dt> 
<dd>The <i>address</i> argument is a null pointer.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>A loop exists in symbolic links encountered during resolution of the pathname in <i>address</i>.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a component of a pathname is longer than {NAME_MAX}.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A component of the path prefix of the pathname in <i>address</i> does not name an existing file or the pathname is an empty string.</dd> 
<dt><b>ENOENT</b> or <b>ENOTDIR</b></dt> 
<dd>The pathname in <i>address</i> contains at least one non-&lt;slash&gt; character and ends with one or more trailing &lt;slash&gt; characters. If the pathname without the trailing &lt;slash&gt; characters would name an existing file, an <b>[ENOENT]</b> error shall not occur.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of the path prefix of the pathname in <i>address</i> names an existing file that is neither a directory nor a symbolic link to a directory, or the pathname in <i>address</i> contains at least one non-&lt;slash&gt; character and ends with one or more trailing &lt;slash&gt; characters and the last pathname component names an existing file that is neither a directory nor a symbolic link to a directory.</dd> 
<dt><b>EROFS</b></dt> 
<dd>The name would reside on a read-only file system.</dd>
</dl>
<p>The <i>bind</i>() function may fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The specified address is protected and the current user does not have permission to bind to it.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>address_len</i> argument is not a valid length for the address family.</dd> 
<dt><b>EISCONN</b></dt> 
<dd>The socket is already connected.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>More than {SYMLOOP_MAX} symbolic links were encountered during resolution of the pathname in <i>address</i>.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a pathname exceeds {PATH_MAX}, or pathname resolution of a symbolic link produced an intermediate result with a length that exceeds {PATH_MAX}.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>The following code segment shows how to create a socket and bind it to a name in the AF_UNIX domain.</p>
 <pre>#define MY_SOCK_PATH &quot;/somepath&quot;</pre>
<pre>int sfd;
struct sockaddr_un my_addr;</pre>
<pre>sfd = socket(AF_UNIX, SOCK_STREAM, 0);
if (sfd == -1)
    /* Handle error */;</pre>
<pre>memset(&amp;my_addr, '\0', sizeof(struct sockaddr_un));
                     /* Clear structure */
my_addr.sun_family = AF_UNIX;
strncpy(my_addr.sun_path, MY_SOCK_PATH, sizeof(my_addr.sun_path) -1);</pre>
<pre>if (bind(sfd, (struct sockaddr *) &amp;my_addr,
    sizeof(struct sockaddr_un)) == -1)
    /* Handle error */;</pre> <h2>APPLICATION USAGE</h2>
<p>An application program can retrieve the assigned socket name with the <i>getsockname</i>() function.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>connect</i>()</i>, <i><i>getsockname</i>()</i>, <i><i>listen</i>()</i>, <i><i>socket</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_socket.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
