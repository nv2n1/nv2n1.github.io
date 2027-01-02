---
title: "rtp.h(3)"
name: "rtp-h"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtp-h/"
description: "rtp.h – Generic and audio/video profile specific RTP interface of ccRTP."
---

<p>rtp.h – Generic and audio/video profile specific RTP interface of ccRTP.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ccrtp/cqueue.h&gt;
#include &lt;ccrtp/channel.h&gt;</code></pre><h3>Classes</h3><p>class TRTPSessionBase&lt; RTPDataChannel, RTCPChannel, ServiceQueue &gt; class SingleThreadRTPSession&lt; RTPDataChannel, RTCPChannel, ServiceQueue &gt; This template class adds the threading aspect to the RTPSessionBase template in one of the many possible ways.</p><h3>Typedefs</h3><pre><code>typedef SingleThreadRTPSession RTPSession
Uses two pairs of sockets for RTP data and RTCP transmission/reception. typedef RTPSession RTPSocket
Alias for RTPSession. typedef SingleThreadRTPSession&lt; SymmetricRTPChannel, SymmetricRTPChannel &gt; SymmetricRTPSession
Uses one pair of sockets, (1) for RTP data and (2) for RTCP transmission/reception.</code></pre><h2>Detailed Description</h2>
<p>Generic and audio/video profile specific RTP interface of ccRTP.</p>
<p>The classes and types in this header provide general RTP functionality (following RFC 3550) as well as audio/video RTP profile specific functionality (following RFC 3551).</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
