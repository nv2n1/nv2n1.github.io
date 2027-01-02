---
title: "RTCPCompoundHandler_NACKPacket(3)"
name: "rtcpcompoundhandler_nackpacket"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcpcompoundhandler_nackpacket/"
description: "RTCPCompoundHandler::NACKPacket – Struct for Negative ACKnowledgements (NACK) RTCP packet."
---

<p>RTCPCompoundHandler::NACKPacket – Struct for Negative ACKnowledgements (NACK) RTCP packet.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rtcppkt.h&gt;</code></pre><h3>Public Attributes</h3><p>uint32 ssrc ssrc identifier of source. uint16 fsn First Sequence Number lost. uint16 blp Bitmask of following Lost Packets.</p><h2>Detailed Description</h2>
<p>Struct for Negative ACKnowledgements (NACK) RTCP packet.</p>
<p>Specific for H.261 sessions (see RFC 2032).</p> <h2>Member Data Documentation</h2> <h3>uint16 RTCPCompoundHandler::NACKPacket::blp</h3>
<p>Bitmask of following Lost Packets.</p> <h3>uint16 RTCPCompoundHandler::NACKPacket::fsn</h3>
<p>First Sequence Number lost.</p> <h3>uint32 RTCPCompoundHandler::NACKPacket::ssrc</h3>
<p>ssrc identifier of source.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
