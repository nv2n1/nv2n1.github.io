---
title: "sd_is_socket_unix(3)"
name: "sd_is_socket_unix"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_is_socket_unix/"
description: "sd_is_fifo, sd_is_socket, sd_is_socket_inet, sd_is_socket_unix, sd_is_socket_sockaddr, sd_is_mq, sd_is_special – Check the type of a file descriptor"
---

<p>sd_is_fifo, sd_is_socket, sd_is_socket_inet, sd_is_socket_unix, sd_is_socket_sockaddr, sd_is_mq, sd_is_special – Check the type of a file descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-daemon.h&gt;
int sd_is_fifo(int fd,
    const char *path);
int sd_is_socket(int fd,
    int family, int type,
    int listening);
int sd_is_socket_inet(int fd,
    int family, int type,
    int listening,
  uint16_t port);
int sd_is_socket_sockaddr(int fd,
    int type,
    const struct sockaddr *addr,
    unsigned addr_len,
    int listening);
int sd_is_socket_unix(int fd,
    int type, int listening,
    const char *path,
    size_t length);
int sd_is_mq(int fd,
    const char *path);
int sd_is_special(int fd,
    const char *path);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_is_fifo()</b> may be called to check whether the specified file descriptor refers to a FIFO or pipe. If the <i>path</i> parameter is not <b>NULL</b>, it is checked whether the FIFO is bound to the specified file system path.</p>
<p><b>sd_is_socket()</b> may be called to check whether the specified file descriptor refers to a socket. If the <i>family</i> parameter is not <b>AF_UNSPEC</b>, it is checked whether the socket is of the specified family (<b>AF_UNIX</b>, <b>AF_INET</b>, ...). If the <i>type</i> parameter is not 0, it is checked whether the socket is of the specified type (<b>SOCK_STREAM</b>, <b>SOCK_DGRAM</b>, ...). If the <i>listening</i> parameter is positive, it is checked whether the socket is in accepting mode, i.e. <b>listen()</b> has been called for it. If <i>listening</i> is 0, it is checked whether the socket is not in this mode. If the parameter is negative, no such check is made. The <i>listening</i> parameter should only be used for stream sockets and should be set to a negative value otherwise.</p>
<p><b>sd_is_socket_inet()</b> is similar to <b>sd_is_socket()</b>, but optionally checks the IPv4 or IPv6 port number the socket is bound to, unless <i>port</i> is zero. For this call <i>family</i> must be passed as either <b>AF_UNSPEC</b>, <b>AF_INET</b>, or <b>AF_INET6</b>.</p>
<p><b>sd_is_socket_sockaddr()</b> is similar to <b>sd_is_socket_inet()</b>, but checks if the socket is bound to the address specified by <i>addr</i>. The <i>family</i> specified by <i>addr</i> must be either <b>AF_INET</b> or <b>AF_INET6</b> and <i>addr_len</i> must be large enough for that family. If <i>addr</i> specifies a non-zero port, it is also checked if the socket is bound to this port. In addition, for IPv6, if <i>addr</i> specifies non-zero <i>sin6_flowinfo</i> or <i>sin6_scope_id</i>, it is checked if the socket has the same values.</p>
<p><b>sd_is_socket_unix()</b> is similar to <b>sd_is_socket()</b> but optionally checks the <b>AF_UNIX</b> path the socket is bound to, unless the <i>path</i> parameter is <b>NULL</b>. For normal file system <b>AF_UNIX</b> sockets, set the <i>length</i> parameter to 0. For Linux abstract namespace sockets, set the <i>length</i> to the size of the address, including the initial 0 byte, and set the <i>path</i> to the initial 0 byte of the socket address.</p>
<p><b>sd_is_mq()</b> may be called to check whether the specified file descriptor refers to a POSIX message queue. If the <i>path</i> parameter is not <b>NULL</b>, it is checked whether the message queue is bound to the specified name.</p>
<p><b>sd_is_special()</b> may be called to check whether the specified file descriptor refers to a special file. If the <i>path</i> parameter is not <b>NULL</b>, it is checked whether the file descriptor is bound to the specified filename. Special files in this context are character device nodes and files in /proc/ or /sys/.</p> <h2>RETURN VALUE</h2>
<p>On failure, these calls return a negative errno-style error code. If the file descriptor is of the specified type and bound to the specified address, a positive return value is returned, otherwise zero.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>Internally, these functions use a combination of <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2) and <b><a href="/docs/linux/man/2-getsockname/">getsockname</a></b>(2) to check the file descriptor type and where it is bound to.</p> <h2>HISTORY</h2>
<p><b>sd_is_special()</b> was added in version 209.</p>
<p><b>sd_is_socket_sockaddr()</b> was added in version 233.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-daemon/">sd-daemon</a></b>(3), <b><a href="/docs/linux/man/3-sd_listen_fds/">sd_listen_fds</a></b>(3), <b><a href="/docs/linux/man/5-systemd-service/">systemd.service</a></b>(5), <b><a href="/docs/linux/man/5-systemd-socket/">systemd.socket</a></b>(5), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7), <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7), <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7), <b><a href="/docs/linux/man/7-fifo/">fifo</a></b>(7), <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7).</p>
