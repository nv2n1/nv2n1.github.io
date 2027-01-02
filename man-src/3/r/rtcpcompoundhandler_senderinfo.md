---
title: "RTCPCompoundHandler_SenderInfo(3)"
name: "rtcpcompoundhandler_senderinfo"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcpcompoundhandler_senderinfo/"
description: "RTCPCompoundHandler::SenderInfo – Struct for the sender info block in a SR (sender report) RTCP packet."
---

<p>RTCPCompoundHandler::SenderInfo – Struct for the sender info block in a SR (sender report) RTCP packet.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rtcppkt.h&gt;</code></pre><h3>Public Attributes</h3><p>uint32 NTPMSW NTP timestamp higher octets. uint32 NTPLSW NTP timestamp lower octets. uint32 RTPTimestamp RTP timestamp. uint32 packetCount cumulative packet counter. uint32 octetCount cumulative octet counter.</p><h2>Detailed Description</h2>
<p>Struct for the sender info block in a SR (sender report) RTCP packet.</p> <h2>Member Data Documentation</h2> <h3>uint32 RTCPCompoundHandler::SenderInfo::NTPLSW</h3>
<p>NTP timestamp lower octets.</p> <h3>uint32 RTCPCompoundHandler::SenderInfo::NTPMSW</h3>
<p>NTP timestamp higher octets.</p> <h3>uint32 RTCPCompoundHandler::SenderInfo::octetCount</h3>
<p>cumulative octet counter.</p> <h3>uint32 RTCPCompoundHandler::SenderInfo::packetCount</h3>
<p>cumulative packet counter.</p> <h3>uint32 RTCPCompoundHandler::SenderInfo::RTPTimestamp</h3>
<p>RTP timestamp.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
