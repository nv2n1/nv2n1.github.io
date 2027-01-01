---
title: "remctl_open_addrinfo(3)"
name: "remctl_open_addrinfo"
section: "3"
letter: "r"
url: "/docs/linux/man/3-remctl_open_addrinfo/"
description: "remctl_open – Connect to a remote remctl server"
---

<p>remctl_open – Connect to a remote remctl server</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;remctl.h&gt;
int remctl_open(struct remctl *r, const char *host,
unsigned short port,
const char *principal);
int remctl_open_addrinfo(struct remctl *r, const char *host,
const struct addrinfo *ai,
const char *principal);
int remctl_open_sockaddr(struct remctl *r, const char *host,
const struct sockaddr *addr, int addrlen,
const char *principal);
int remctl_open_fd(struct remctl *r, const char *host,
int fd, const char *principal);</code></pre><h2>DESCRIPTION</h2>
<p><b>remctl_open()</b> opens a TCP connection to the given <i>host</i> on the given <i>port</i> and then authenticates using the remctl protocol and the service principal <i>principal</i>. <i>r</i> is a remctl struct created via <b>remctl_new()</b>. <i>host</i> must not be NULL. If <i>port</i> is 0, the library first attempts to connect to the registered port of 4373 and then tries the legacy port of 4444 if that fails. Future versions of the library will drop this fallback to 4444. If <i>principal</i> is NULL, a service principal of &quot;host/<i>host</i>&quot; is used, with the realm determined by domain-realm mapping.</p>
<p><b>remctl_open_addrinfo()</b> operates in the same manner as <b>remctl_open()</b>, but connects to the first usable address in <i>ai</i>, which must be a list of results as returned by <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3). The <i>host</i> is used only to form the default service principal, and may be NULL if <i>principal</i> is not NULL.</p>
<p><b>remctl_open_sockaddr()</b> is equivalent to <b>remctl_open_addrinfo()</b> with a single addrinfo structure specifying the use of TCP with socket address <i>addr</i> and length <i>addrlen</i>.</p>
<p><b>remctl_open_fd()</b> operates in the same manner as <b>remctl_open_addrinfo()</b>, but uses an already-established TCP connection identified by the file descriptor <i>fd</i>. On Windows, <i>fd</i> is of type &quot;SOCKET&quot; and must be a valid socket descriptor.</p>
<p>If no principal is specified and the default is used, the underlying GSS-API library may canonicalize <i>host</i> via DNS before determining the service principal, depending on your library configuration. Specifying a principal disables this behavior.</p>
<p>The remctl protocol uses Kerberos via GSS-API for authentication. The underlying GSS-API library will use the default ticket cache for authentication, so to successfully use <b>remctl_open()</b>, the caller should already have Kerberos tickets for an appropriate realm stored in its default ticket cache. The environment variable KRB5CCNAME or the <b><a href="/docs/linux/man/3-remctl_set_ccache/">remctl_set_ccache</a></b>(3) function can be used to control which ticket cache is used.</p>
<p>To control the timeout for the connect and for subsequent calls, see the <b><a href="/docs/linux/man/3-remctl_set_timeout/">remctl_set_timeout</a></b>(3) function. To control the source IP used by <b>remctl_open()</b>, <b>remctl_open_addrinfo()</b>, and <b>remctl_open_sockaddr()</b>, see the <b><a href="/docs/linux/man/3-remctl_set_source_ip/">remctl_set_source_ip</a></b>(3) function.</p> <h2>RETURN VALUE</h2>
<p><b>remctl_open()</b> returns true on success and false on failure. On failure, the caller should call <b>remctl_error()</b> to retrieve the error message.</p> <h2>COMPATIBILITY</h2>
<p>The <b>remctl_open()</b> interface has been provided by the remctl client library since its initial release in version 2.0. <b>remctl_open_addrinfo()</b>, <b>remctl_open_sockaddr()</b>, and <b>remctl_open_fd()</b> were added in version 3.4.</p>
<p>The default port was changed to the IANA-registered port of 4373 in version 2.11.</p>
<p>Support for IPv6 was added in version 2.4.</p> <h2>CAVEATS</h2>
<p>If the <i>principal</i> argument to <b>remctl_open()</b> is NULL, most GSS-API libraries will canonicalize the <i>host</i> using DNS before deriving the principal name from it. This means that when connecting to a remctl server via a CNAME, <b>remctl_open()</b> will normally authenticate using a principal based on the canonical name of the host instead of the specified <i>host</i> parameter. This behavior may cause problems if two consecutive DNS lookups of <i>host</i> may return two different results, such as with some DNS-based load-balancing systems.</p>
<p>The canonicalization behavior is controlled by the GSS-API library; with the MIT Kerberos GSS-API library, canonicalization can be disabled by setting &quot;rdns&quot; to false in the [libdefaults] section of <i>krb5.conf</i>. It can also be disabled by passing an explicit Kerberos principal name via the <i>principal</i> argument, which will then be used without changes. If canonicalization is desired, the caller may wish to canonicalize <i>host</i> before calling <b>remctl_open()</b> to avoid problems with multiple DNS calls returning different results.</p>
<p>The default behavior, when a port of 0 is given, of trying 4373 and falling back to 4444 will be removed in a future version of this library in favor of using the &quot;remctl&quot; service in <i>/etc/services</i> if set and then falling back on only 4373. 4444 was the poorly-chosen original remctl port and should be phased out.</p>
<p>Connections established using the alternate-open interfaces <b>remctl_open_fd()</b>, <b>remctl_open_addrinfo()</b>, and <b>remctl_open_sockaddr()</b> do not support the automatic connection-reopening which is used to give the illusion of a single long-lived connection when sending multiple commands to a server which supports only version 1 of the remctl protocol. Therefore, when using these interfaces to open a connection to such a server, it will only be possible to send a single command, after which the connection must be closed and reopened before another command can be sent.</p> <h2>NOTES</h2>
<p>The remctl port number, 4373, was derived by tracing the diagonals of a QWERTY keyboard up from the letters &quot;remc&quot; to the number row.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2009, 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
<p>SPDX-License-Identifier: FSFAP</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-remctl_new/">remctl_new</a></b>(3), <b><a href="/docs/linux/man/3-remctl_error/">remctl_error</a></b>(3), <b><a href="/docs/linux/man/3-remctl_set_ccache/">remctl_set_ccache</a></b>(3), <b><a href="/docs/linux/man/3-remctl_set_source_ip/">remctl_set_source_ip</a></b>(3), <b><a href="/docs/linux/man/3-remctl_set_timeout/">remctl_set_timeout</a></b>(3)</p>
<p>The current version of the remctl library and complete details of the remctl protocol are available from its web page at &lt;https://www.eyrie.org/~eagle/software/remctl/&gt;.</p>
