---
title: "rtpext(3)"
name: "rtpext"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtpext/"
description: "rtpext – ccRTP Extension classes"
---

<p>rtpext – ccRTP Extension classes</p> <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>class RTPDuplex A peer associated RTP socket pair for physically connected peer hosts.</p><h3>Functions</h3><pre><code>RTPDuplex::RTPDuplex (const InetAddress &amp;bind, tpport_t local, tpport_t remote)
virtual RTPDuplex::~RTPDuplex ()
UDPTransmit::Error RTPDuplex::connect (const InetHostAddress &amp;host, tpport_t port=0)
bool RTPDuplex::isPendingData (microtimeout_t timeout)
size_t RTPDuplex::sendData (const unsigned char *const buffer, size_t len)
size_t RTPDuplex::recvData (unsigned char *buffer, size_t len, InetHostAddress &amp;na, tpport_t &amp;tp)
void RTPDuplex::setDataPeer (const InetAddress &amp;, tpport_t)
void RTPDuplex::setControlPeer (const InetAddress &amp;, tpport_t)
size_t RTPDuplex::getNextDataPacketSize () const
SyncSource &amp; RTPDuplex::getPeer ()</code></pre> <h2>Function Documentation</h2> <h3>UDPTransmit::Error RTPDuplex::connect (const InetHostAddress &amp; host, tpport_t port = 0)</h3>
<p><b>Parameters</b></p>
<p><i>host</i> peer address
<br/>
<i>port</i> peer port. If not specified, the same as the local is used</p>
<p><b>Returns</b></p>
<p>socket status</p>
<p><b>Examples</b> <br/> <b>rtpduphello.cpp</b>.</p> <h3>size_t RTPDuplex::getNextDataPacketSize () const [inline], [protected], [virtual]</h3>
<p>Implements <b>IncomingDataQueue</b>.</p> <h3><b>SyncSource</b> &amp; RTPDuplex::getPeer () [protected]</h3>
<p><b>Returns</b></p>
<p>the associated peer information</p> <h3>bool RTPDuplex::isPendingData (<b>microtimeout_t</b> timeout) [inline], [protected], [virtual]</h3>
<p><b>Parameters</b></p>
<p><i>timeout</i> how much time to wait for new data</p>
<p><b>Returns</b></p>
<p>if there is some new data</p>
<p>Implements <b>RTPDataQueue</b>.</p> <h3>size_t RTPDuplex::recvData (unsigned char * buffer, size_t len, InetHostAddress &amp; na, tpport_t &amp; tp) [inline], [protected], [virtual]</h3>
<p><b>Parameters</b></p>
<p><i>buffer</i> where to store the retrieved data
<br/>
<i>len</i> how many octets to read
<br/>
<i>na</i> Source network address.
<br/>
<i>tp</i> Source transport port.</p>
<p><b>Returns</b></p>
<p>number of octets read</p>
<p>Implements <b>IncomingDataQueue</b>.</p> <h3>RTPDuplex::RTPDuplex (const InetAddress &amp; bind, tpport_t local, tpport_t remote)</h3>
<p><b>Parameters</b></p>
<p><i>bind</i> network address this socket is to be bound
<br/>
<i>local</i> transport port this socket is to be bound
<br/>
<i>remote</i> peer transpor port</p> <h3>size_t RTPDuplex::sendData (const unsigned char *const buffer, size_t len) [inline], [protected], [virtual]</h3>
<p><b>Parameters</b></p>
<p><i>buffer</i> pointer to data to be written
<br/>
<i>len</i> how many octets to write</p>
<p><b>Returns</b></p>
<p>number of octets written</p>
<p>Reimplemented from <b>OutgoingDataQueue</b>.</p> <h3>void RTPDuplex::setControlPeer (const InetAddress &amp; , tpport_t ) [inline], [protected], [virtual]</h3>
<p><b>Parameters</b></p>
<p><i>-</i> peer host network address.
<br/>
<i>-</i> peer host RTCP transport port.</p>
<p>Reimplemented from <b>OutgoingDataQueue</b>.</p> <h3>void RTPDuplex::setDataPeer (const InetAddress &amp; , tpport_t ) [inline], [protected], [virtual]</h3>
<p><b>Parameters</b></p>
<p><i>-</i> peer host network address.
<br/>
<i>-</i> peer host RTP data transport port.</p>
<p>Reimplemented from <b>OutgoingDataQueue</b>.</p> <h3>virtual RTPDuplex::~RTPDuplex () [virtual]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
