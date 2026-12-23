---
title: "sockaddr_storage(3)"
name: "sockaddr_storage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sockaddr_storage/"
description: "sockaddr, sockaddr_storage, socklen_t – socket address"
---

<p>sockaddr, sockaddr_storage, socklen_t – socket address</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
struct sockaddr {
    sa_family_t     sa_family;      /* Address family */
    char            sa_data[];      /* Socket address */
};
struct sockaddr_storage {
    sa_family_t     ss_family;      /* Address family */
};
typedef /* ... */ socklen_t;
typedef /* ... */ sa_family_t;
</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><i>sockaddr</i></dt> 
<dd>Describes a socket address.</dd> 
<dt><i>sockaddr_storage</i></dt> 
<dd>A structure at least as large as any other <i>sockaddr_</i>* address structures. It's aligned so that a pointer to it can be cast as a pointer to other <i>sockaddr_</i>* structures and used to access its fields.</dd> 
<dt><i>socklen_t</i></dt> 
<dd>Describes the length of a socket address. This is an integer type of at least 32 bits.</dd> 
<dt><i>sa_family_t</i></dt> 
<dd>Describes a socket's protocol family. This is an unsigned integer type.</dd>
</dl> <h3>Internet domain sockets</h3>
<p>See <b>sockaddr_in</b>(3type) and <b>sockaddr_in6</b>(3type).</p> <h3>UNIX domain sockets</h3>
<p>See <b><a href="/docs/linux/man/3-sockaddr_un/">sockaddr_un</a></b>(3type).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p>
<p><i>socklen_t</i> was invented by POSIX. See also <b><a href="/docs/linux/man/2-accept/">accept</a></b>(2).</p>
<p>These structures were invented before modern ISO C strict-aliasing rules. If aliasing rules are applied strictly, these structures would be extremely difficult to use without invoking undefined behavior. POSIX.1-2024 fixed this by requiring that implementations make sure that these structures can be safely used as they were designed.</p> <h2>NOTES</h2>
<p><i>socklen_t</i> is also defined in <i>&lt;netdb.h&gt;</i>.</p>
<p><i>sa_family_t</i> is also defined in <i>&lt;netinet/in.h&gt;</i> and <i>&lt;sys/un.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-accept/">accept</a></b>(2), <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2), <b><a href="/docs/linux/man/2-getpeername/">getpeername</a></b>(2), <b><a href="/docs/linux/man/2-getsockname/">getsockname</a></b>(2), <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2), <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/2-socketpair/">socketpair</a></b>(2), <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3), <b><a href="/docs/linux/man/3-gethostbyaddr/">gethostbyaddr</a></b>(3), <b><a href="/docs/linux/man/3-getnameinfo/">getnameinfo</a></b>(3), <b><a href="/docs/linux/man/3-htonl/">htonl</a></b>(3), <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7)</p>
