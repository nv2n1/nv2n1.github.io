---
title: "RTCPCompoundHandler_RTCPPacket(3)"
name: "rtcpcompoundhandler_rtcppacket"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcpcompoundhandler_rtcppacket/"
description: "RTCPCompoundHandler::RTCPPacket – Struct representing general RTCP packet headers as they are sent through the network."
---

<p>RTCPCompoundHandler::RTCPPacket – Struct representing general RTCP packet headers as they are sent through the network.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rtcppkt.h&gt;</code></pre><h3>Public Types</h3><p>enum Type { tSR = 200, tRR, tSDES, tBYE, tAPP, tFIR = 192, tNACK = 193, tXR } rtp.h cc++/rtp.h</p><h3>Public Member Functions</h3><p>uint32 getLength () const Get the packet length specified in its header, in octets and in host order. uint32 getSSRC () const Get the SSRC identifier specified in the packet header, in host order.</p><h3>Public Attributes</h3><p>RTCPFixedHeader fh Fixed RTCP header. union { SendReport SR RecvReport RR SDESChunk SDES BYEPacket BYE APPPacket APP NACKPacket NACK FIRPacket FIR } info Union for SR, RR, SDES, BYE and APP.</p><h2>Detailed Description</h2>
<p>Struct representing general RTCP packet headers as they are sent through the network.</p>
<p>This struct consists of a fixed header, always at the beginning of any RTCP packet, and a union for all the RTCP packet types supported.</p> <h2>Member Enumeration Documentation</h2> <h3>enum <b>RTCPCompoundHandler::RTCPPacket::Type</b></h3>
<p><b>rtp.h</b> cc++/rtp.h RTCP packet types. They are registered with IANA.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>tSR </i></b></dt> 
<dd>Sender Report.</dd> 
<dt><b><i>tRR </i></b></dt> 
<dd>Receiver Report.</dd> 
<dt><b><i>tSDES </i></b></dt> 
<dd>Source DEScription.</dd> 
<dt><b><i>tBYE </i></b></dt> 
<dd>End of participation.</dd> 
<dt><b><i>tAPP </i></b></dt> 
<dd>APPlication specific.</dd> 
<dt><b><i>tFIR </i></b></dt> 
<dd>Full Intra-frame request.</dd> 
<dt><b><i>tNACK </i></b></dt> 
<dd>Negative ACK.</dd> 
<dt><b><i>tXR </i></b></dt> 
<dd>Extended Report.</dd>
</dl> <h2>Member Function Documentation</h2> <h3>uint32 RTCPCompoundHandler::RTCPPacket::getLength () const [inline]</h3>
<p>Get the packet length specified in its header, in octets and in host order.</p> <h3>uint32 RTCPCompoundHandler::RTCPPacket::getSSRC () const [inline]</h3>
<p>Get the SSRC identifier specified in the packet header, in host order.</p> <h2>Member Data Documentation</h2> <h3><b>APPPacket</b> RTCPCompoundHandler::RTCPPacket::APP</h3> <h3><b>BYEPacket</b> RTCPCompoundHandler::RTCPPacket::BYE</h3> <h3><b>RTCPFixedHeader</b> RTCPCompoundHandler::RTCPPacket::fh</h3>
<p>Fixed RTCP header.</p> <h3><b>FIRPacket</b> RTCPCompoundHandler::RTCPPacket::FIR</h3> <h3>union { ... } RTCPCompoundHandler::RTCPPacket::info</h3>
<p>Union for SR, RR, SDES, BYE and APP.</p> <h3><b>NACKPacket</b> RTCPCompoundHandler::RTCPPacket::NACK</h3> <h3><b>RecvReport</b> RTCPCompoundHandler::RTCPPacket::RR</h3> <h3><b>SDESChunk</b> RTCPCompoundHandler::RTCPPacket::SDES</h3> <h3><b>SendReport</b> RTCPCompoundHandler::RTCPPacket::SR</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
