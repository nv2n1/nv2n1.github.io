---
title: "RTCPCompoundHandler_APPPacket(3)"
name: "rtcpcompoundhandler_apppacket"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcpcompoundhandler_apppacket/"
description: "RTCPCompoundHandler::APPPacket – Struct for APP (application specific) RTCP packets."
---

<p>RTCPCompoundHandler::APPPacket – Struct for APP (application specific) RTCP packets.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rtcppkt.h&gt;</code></pre><h3>Public Attributes</h3><p>uint32 ssrc ssrc identifier of source. char name [4] Name of the APP packet,. unsigned char data [1] interpreted as a sequence of four characters.</p><h2>Detailed Description</h2>
<p>Struct for APP (application specific) RTCP packets.</p> <h2>Member Data Documentation</h2> <h3>unsigned char RTCPCompoundHandler::APPPacket::data[1]</h3>
<p>interpreted as a sequence of four characters. application dependent data.</p> <h3>char RTCPCompoundHandler::APPPacket::name[4]</h3>
<p>Name of the APP packet,.</p> <h3>uint32 RTCPCompoundHandler::APPPacket::ssrc</h3>
<p>ssrc identifier of source.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
