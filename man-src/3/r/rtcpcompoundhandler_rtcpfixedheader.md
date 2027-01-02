---
title: "RTCPCompoundHandler_RTCPFixedHeader(3)"
name: "rtcpcompoundhandler_rtcpfixedheader"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcpcompoundhandler_rtcpfixedheader/"
description: "RTCPCompoundHandler::RTCPFixedHeader – Fixed RTCP packet header."
---

<p>RTCPCompoundHandler::RTCPFixedHeader – Fixed RTCP packet header.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rtcppkt.h&gt;</code></pre><h3>Public Attributes</h3><p>unsigned char version:2 &lt; For big endian boxes unsigned char padding:1 Padding bit. unsigned char block_count:5 Number of RR, SR, or SDES chunks. uint8 type type of RTCP packet. uint16 length number of 32-bit words in the packet (minus one).</p><h2>Detailed Description</h2>
<p>Fixed RTCP packet header.</p>
<p>First 32-bit word in any RTCP packet.</p> <h2>Member Data Documentation</h2> <h3>unsigned char RTCPCompoundHandler::RTCPFixedHeader::block_count</h3>
<p>Number of RR, SR, or SDES chunks.</p> <h3>uint16 RTCPCompoundHandler::RTCPFixedHeader::length</h3>
<p>number of 32-bit words in the packet (<i>minus one</i>).</p> <h3>unsigned char RTCPCompoundHandler::RTCPFixedHeader::padding</h3>
<p>Padding bit.</p> <h3>uint8 RTCPCompoundHandler::RTCPFixedHeader::type</h3>
<p>type of RTCP packet.</p> <h3>unsigned char RTCPCompoundHandler::RTCPFixedHeader::version</h3>
<p>&lt; For big endian boxes Version, currently 2.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
