---
title: "nng_sockaddr_zt(5)"
name: "nng_sockaddr_zt"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_sockaddr_zt/"
description: "nng_sockaddr_zt – ZeroTier socket address"
---

<p>nng_sockaddr_zt – ZeroTier socket address</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
enum sockaddr_family {
    NNG_AF_ZT = 5,
};
typedef struct {
    uint16_t sa_family;
    uint64_t sa_nwid;
    uint64_t sa_nodeid;
    uint32_t sa_port;
} nng_sockaddr_zt;</code></pre><h2>DESCRIPTION</h2>
<p>An nng_sockaddr_zt is the flavor of nng_sockaddr used to represent ZeroTier addresses, including the port number used by the <i>zt</i> transport.</p>

<p><br/>
<b>Important</b></p><p>The ZeroTier transport, and the details of this structure, <br/> are still considered experimental, and subject to change.</p>
 <p>The following structure members are present:</p>
<p>sa_family</p>
<p>This field will always have the value NNG_AF_ZT.</p>
<p>sa_nwid</p> <p>This field holds the ZeroTier network number (or ID). This value is in native byte order.</p> <p>sa_nodeid</p>
<p>This field holds the ZeroTier node ID. This value is in native byte order, and only the lower 40 bits are significant. (ZeroTier node numbers are 40 bits long.) A zero value here is used for a wild-card to indicate that the caller’s own node number be used.</p>
<p>sa_port</p>
<p>This field holds the port number used by the <i>zt</i> transport to distinguish different sockets. This value in native byte order. A zero value here indicates that a port number should be chosen randomly from the ephemeral ports. Only the lower 24 bits of the port number are used.</p>

<p><br/>
<b>Note</b></p><p>ZeroTier port numbers are in <b>native</b> byte order, and are larger <br/> than TCP/IP port numbers. They are also not part of the ZeroTier protocol itself, but defined by the Scalability Protocols binding for them.</p>
 <h2>SEE ALSO</h2>
<p>nng_sockaddr(5), nng_zerotier(7), nng(7)</p>
