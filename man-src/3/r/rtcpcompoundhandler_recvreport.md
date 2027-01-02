---
title: "RTCPCompoundHandler_RecvReport(3)"
name: "rtcpcompoundhandler_recvreport"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcpcompoundhandler_recvreport/"
description: "RTCPCompoundHandler::RecvReport – raw structure of the source and every receiver report in an SR or RR RTCP packet."
---

<p>RTCPCompoundHandler::RecvReport – raw structure of the source and every receiver report in an SR or RR RTCP packet.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rtcppkt.h&gt;</code></pre><h3>Public Attributes</h3><p>uint32 ssrc source identifier. RRBlock blocks [1] receiver report blocks.</p><h2>Detailed Description</h2>
<p>raw structure of the source and every receiver report in an SR or RR RTCP packet.</p> <h2>Member Data Documentation</h2> <h3><b>RRBlock</b> RTCPCompoundHandler::RecvReport::blocks[1]</h3>
<p>receiver report blocks.</p> <h3>uint32 RTCPCompoundHandler::RecvReport::ssrc</h3>
<p>source identifier.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
