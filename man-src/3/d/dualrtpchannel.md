---
title: "DualRTPChannel(3)"
name: "dualrtpchannel"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dualrtpchannel/"
description: "DualRTPChannel< BaseSocket >"
---

<p>DualRTPChannel&lt; BaseSocket &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;channel.h&gt;</code></pre><h3>Public Member Functions</h3><pre><code>DualRTPChannel (const InetAddress &amp;ia, tpport_t port)
~DualRTPChannel ()
bool isPendingRecv (microtimeout_t timeout) const
InetHostAddress getSender (tpport_t &amp;port) const
size_t recv (unsigned char *buffer, size_t len)
size_t getNextPacketSize () const
Socket::Error setMulticast (bool enable)
Socket::Error join (const InetMcastAddress &amp;ia, uint32 iface)
Socket::Error drop (const InetMcastAddress &amp;ia)
Socket::Error setTimeToLive (unsigned char ttl)
void setPeer (const InetAddress &amp;host, tpport_t port)
size_t send (const unsigned char *const buffer, size_t len)
SOCKET getRecvSocket () const
void endSocket ()</code></pre><h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;class BaseSocket&gt; <b>DualRTPChannel</b>&lt; BaseSocket &gt;::DualRTPChannel (const InetAddress &amp; ia, tpport_t port) [inline]</h3> <h3>template&lt;class BaseSocket&gt; <b>DualRTPChannel</b>&lt; BaseSocket &gt;::~<b>DualRTPChannel</b> () [inline]</h3> <h2>Member Function Documentation</h2> <h3>template&lt;class BaseSocket&gt; Socket::Error <b>DualRTPChannel</b>&lt; BaseSocket &gt;::drop (const InetMcastAddress &amp; ia) [inline]</h3> <h3>template&lt;class BaseSocket&gt; void <b>DualRTPChannel</b>&lt; BaseSocket &gt;::endSocket () [inline]</h3> <h3>template&lt;class BaseSocket&gt; size_t <b>DualRTPChannel</b>&lt; BaseSocket &gt;::getNextPacketSize () const [inline]</h3> <h3>template&lt;class BaseSocket&gt; SOCKET <b>DualRTPChannel</b>&lt; BaseSocket &gt;::getRecvSocket () const [inline]</h3> <h3>template&lt;class BaseSocket&gt; InetHostAddress <b>DualRTPChannel</b>&lt; BaseSocket &gt;::getSender (tpport_t &amp; port) const [inline]</h3> <h3>template&lt;class BaseSocket&gt; bool <b>DualRTPChannel</b>&lt; BaseSocket &gt;::isPendingRecv (<b>microtimeout_t</b> timeout) const [inline]</h3> <h3>template&lt;class BaseSocket&gt; Socket::Error <b>DualRTPChannel</b>&lt; BaseSocket &gt;::join (const InetMcastAddress &amp; ia, uint32 iface) [inline]</h3> <h3>template&lt;class BaseSocket&gt; size_t <b>DualRTPChannel</b>&lt; BaseSocket &gt;::recv (unsigned char * buffer, size_t len) [inline]</h3> <h3>template&lt;class BaseSocket&gt; size_t <b>DualRTPChannel</b>&lt; BaseSocket &gt;::send (const unsigned char *const buffer, size_t len) [inline]</h3> <h3>template&lt;class BaseSocket&gt; Socket::Error <b>DualRTPChannel</b>&lt; BaseSocket &gt;::setMulticast (bool enable) [inline]</h3> <h3>template&lt;class BaseSocket&gt; void <b>DualRTPChannel</b>&lt; BaseSocket &gt;::setPeer (const InetAddress &amp; host, tpport_t port) [inline]</h3> <h3>template&lt;class BaseSocket&gt; Socket::Error <b>DualRTPChannel</b>&lt; BaseSocket &gt;::setTimeToLive (unsigned char ttl) [inline]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
