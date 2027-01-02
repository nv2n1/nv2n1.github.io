---
title: "RTCPCompoundHandler_SendReport(3)"
name: "rtcpcompoundhandler_sendreport"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcpcompoundhandler_sendreport/"
description: "RTCPCompoundHandler::SendReport – Struct for SR (sender report) RTCP packets."
---

<p>RTCPCompoundHandler::SendReport – Struct for SR (sender report) RTCP packets.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rtcppkt.h&gt;</code></pre><h3>Public Attributes</h3><p>uint32 ssrc source identifier. SenderInfo sinfo actual sender info. RRBlock blocks [1] possibly several receiver info blocks.</p><h2>Detailed Description</h2>
<p>Struct for SR (sender report) RTCP packets.</p> <h2>Member Data Documentation</h2> <h3><b>RRBlock</b> RTCPCompoundHandler::SendReport::blocks[1]</h3>
<p>possibly several receiver info blocks.</p> <h3><b>SenderInfo</b> RTCPCompoundHandler::SendReport::sinfo</h3>
<p>actual sender info.</p> <h3>uint32 RTCPCompoundHandler::SendReport::ssrc</h3>
<p>source identifier.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
