---
title: "RTCPCompoundHandler_ReceiverInfo(3)"
name: "rtcpcompoundhandler_receiverinfo"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcpcompoundhandler_receiverinfo/"
description: "RTCPCompoundHandler::ReceiverInfo – Struct for the data contained in a receiver info block."
---

<p>RTCPCompoundHandler::ReceiverInfo – Struct for the data contained in a receiver info block.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rtcppkt.h&gt;</code></pre><h3>Public Attributes</h3><p>uint8 fractionLost packet fraction lost. uint8 lostMSB cumulative lost MSB of 3 octets. uint16 lostLSW cumulative lost two LSB. uint32 highestSeqNum highest sequence number. uint32 jitter arrival jitter. uint32 lsr last sender report timestamp. uint32 dlsr delay since last sender report.</p><h2>Detailed Description</h2>
<p>Struct for the data contained in a receiver info block.</p>
<p>Receiver info blocks can be found in SR (sender report) or RR (receiver report) RTCP packets.</p> <h2>Member Data Documentation</h2> <h3>uint32 RTCPCompoundHandler::ReceiverInfo::dlsr</h3>
<p>delay since last sender report.</p> <h3>uint8 RTCPCompoundHandler::ReceiverInfo::fractionLost</h3>
<p>packet fraction lost.</p> <h3>uint32 RTCPCompoundHandler::ReceiverInfo::highestSeqNum</h3>
<p>highest sequence number.</p> <h3>uint32 RTCPCompoundHandler::ReceiverInfo::jitter</h3>
<p>arrival jitter.</p> <h3>uint16 RTCPCompoundHandler::ReceiverInfo::lostLSW</h3>
<p>cumulative lost two LSB.</p> <h3>uint8 RTCPCompoundHandler::ReceiverInfo::lostMSB</h3>
<p>cumulative lost MSB of 3 octets.</p> <h3>uint32 RTCPCompoundHandler::ReceiverInfo::lsr</h3>
<p>last sender report timestamp.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
