---
title: "RTPBaseUDPIPv4Socket(3)"
name: "rtpbaseudpipv4socket"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtpbaseudpipv4socket/"
description: "RTPBaseUDPIPv4Socket – A UDP/IPv4 socket class targeted at RTP stacks."
---

<p>RTPBaseUDPIPv4Socket – A UDP/IPv4 socket class targeted at RTP stacks.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;channel.h&gt;</code></pre><p>Inherits UDPSocket.</p><h3>Public Member Functions</h3><pre><code>RTPBaseUDPIPv4Socket (const InetAddress &amp;ia, tpport_t port)
Constructor for receiver. ~RTPBaseUDPIPv4Socket ()
bool isPendingRecv (microtimeout_t timeout)
InetHostAddress getSender (tpport_t &amp;port) const
size_t recv (unsigned char *buffer, size_t len)
size_t getNextPacketSize () const
Get size of next datagram waiting to be read. Socket::Error setMulticast (bool enable)
Socket::Error join (const InetMcastAddress &amp;ia, uint32 iface)
Socket::Error drop (const InetMcastAddress &amp;ia)
Socket::Error setTimeToLive (unsigned char ttl)
RTPBaseUDPIPv4Socket ()
Constructor for transmitter. void setPeer (const InetAddress &amp;ia, tpport_t port)
size_t send (const unsigned char *const buffer, size_t len)
SOCKET getRecvSocket () const
void endSocket ()</code></pre><h2>Detailed Description</h2>
<p>A UDP/IPv4 socket class targeted at RTP stacks.</p>
<p>This class provides a flat interface that includes all the services required by an RTP stack.</p>

<p>It can be used in two ways:</p>

<p>To instantiate the DualSocket template, which will be used to instantiate an RTP stack template (such as <b>TRTPSessionBase</b>).</p>

<p>To directly instantiate an RTP stack template (such as <b>TRTPSessionBase</b>).</p>

<p>This class offers an example of the interface that other classes should provide in order to specialize the ccRTP stack for different underlying protocols.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>RTPBaseUDPIPv4Socket::RTPBaseUDPIPv4Socket (const InetAddress &amp; ia, tpport_t port) [inline]</h3>
<p>Constructor for receiver.</p> <h3>RTPBaseUDPIPv4Socket::~RTPBaseUDPIPv4Socket () [inline]</h3> <h3>RTPBaseUDPIPv4Socket::RTPBaseUDPIPv4Socket () [inline]</h3>
<p>Constructor for transmitter.</p> <h2>Member Function Documentation</h2> <h3>Socket::Error RTPBaseUDPIPv4Socket::drop (const InetMcastAddress &amp; ia) [inline]</h3> <h3>void RTPBaseUDPIPv4Socket::endSocket () [inline]</h3> <h3>size_t RTPBaseUDPIPv4Socket::getNextPacketSize () const [inline]</h3>
<p>Get size of next datagram waiting to be read.</p> <h3>SOCKET RTPBaseUDPIPv4Socket::getRecvSocket () const [inline]</h3> <h3>InetHostAddress RTPBaseUDPIPv4Socket::getSender (tpport_t &amp; port) const [inline]</h3> <h3>bool RTPBaseUDPIPv4Socket::isPendingRecv (<b>microtimeout_t</b> timeout) [inline]</h3> <h3>Socket::Error RTPBaseUDPIPv4Socket::join (const InetMcastAddress &amp; ia, uint32 iface) [inline]</h3> <h3>size_t RTPBaseUDPIPv4Socket::recv (unsigned char * buffer, size_t len) [inline]</h3> <h3>size_t RTPBaseUDPIPv4Socket::send (const unsigned char *const buffer, size_t len) [inline]</h3> <h3>Socket::Error RTPBaseUDPIPv4Socket::setMulticast (bool enable) [inline]</h3> <h3>void RTPBaseUDPIPv4Socket::setPeer (const InetAddress &amp; ia, tpport_t port) [inline]</h3> <h3>Socket::Error RTPBaseUDPIPv4Socket::setTimeToLive (unsigned char ttl) [inline]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
