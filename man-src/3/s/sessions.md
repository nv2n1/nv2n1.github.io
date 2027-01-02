---
title: "sessions(3)"
name: "sessions"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sessions/"
description: "sessions – RTP sessions."
---

<p>sessions – RTP sessions.</p> <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>class TRTPSessionBase&lt; RTPDataChannel, RTCPChannel, ServiceQueue &gt; class SingleThreadRTPSession&lt; RTPDataChannel, RTCPChannel, ServiceQueue &gt; This template class adds the threading aspect to the RTPSessionBase template in one of the many possible ways. class RTPSessionBase Generic RTP protocol stack for exchange of realtime data.</p><h3>Typedefs</h3><pre><code>typedef SingleThreadRTPSession RTPSession
Uses two pairs of sockets for RTP data and RTCP transmission/reception. typedef RTPSession RTPSocket
Alias for RTPSession. typedef SingleThreadRTPSession&lt; SymmetricRTPChannel, SymmetricRTPChannel &gt; SymmetricRTPSession
Uses one pair of sockets, (1) for RTP data and (2) for RTCP transmission/reception.</code></pre> <h2>Typedef Documentation</h2> <h3>typedef <b>SingleThreadRTPSession</b> <b>RTPSession</b></h3>
<p>Uses two pairs of sockets for RTP data and RTCP transmission/reception. UDP/IPv4 RTP Session scheduled by one thread of execution.</p>
<p><b>Examples</b> <br/> <b>audiorx.cpp</b>, <b>audiotx.cpp</b>, <b>ccrtptest.cpp</b>, <b>rtphello.cpp</b>, <b>rtplisten.cpp</b>, and <b>rtpsend.cpp</b>.</p> <h3>typedef <b>RTPSession</b> <b>RTPSocket</b></h3>
<p>Alias for <b>RTPSession</b>.</p> <h3>typedef <b>SingleThreadRTPSession</b>&lt;<b>SymmetricRTPChannel</b>, <b>SymmetricRTPChannel</b>&gt; <b>SymmetricRTPSession</b></h3>
<p>Uses one pair of sockets, (1) for RTP data and (2) for RTCP transmission/reception. Symmetric UDP/IPv4 RTP session scheduled by one thread of execution.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
