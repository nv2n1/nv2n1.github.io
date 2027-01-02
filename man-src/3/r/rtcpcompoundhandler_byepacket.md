---
title: "RTCPCompoundHandler_BYEPacket(3)"
name: "rtcpcompoundhandler_byepacket"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcpcompoundhandler_byepacket/"
description: "RTCPCompoundHandler::BYEPacket – Struct for BYE (leaving session) RTCP packets."
---

<p>RTCPCompoundHandler::BYEPacket – Struct for BYE (leaving session) RTCP packets.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rtcppkt.h&gt;</code></pre><h3>Public Attributes</h3><p>uint32 ssrc ssrc identifier of source leaving. uint8 length [optional] length of reason.</p><h2>Detailed Description</h2>
<p>Struct for BYE (leaving session) RTCP packets.</p> <h2>Member Data Documentation</h2> <h3>uint8 RTCPCompoundHandler::BYEPacket::length</h3>
<p>[optional] length of reason.</p> <h3>uint32 RTCPCompoundHandler::BYEPacket::ssrc</h3>
<p>ssrc identifier of source leaving.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
