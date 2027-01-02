---
title: "RTCPCompoundHandler(3)"
name: "rtcpcompoundhandler"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcpcompoundhandler/"
description: "RTCPCompoundHandler – low level structs and RTCP packet parsing and building methods."
---

<p>RTCPCompoundHandler – low level structs and RTCP packet parsing and building methods.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rtcppkt.h&gt;</code></pre><p>Inherited by QueueRTCPManager [protected].</p><h3>Classes</h3><p>struct ReceiverInfo Struct for the data contained in a receiver info block. struct RRBlock Struct for a receiver info block in a SR (sender report) or an RR (receiver report) RTCP packet. struct RecvReport raw structure of the source and every receiver report in an SR or RR RTCP packet. struct SenderInfo Struct for the sender info block in a SR (sender report) RTCP packet. struct SendReport Struct for SR (sender report) RTCP packets. struct SDESItem Struct for an item description of a SDES packet. struct SDESChunk Struct for a chunk of items in a SDES RTCP packet. struct BYEPacket Struct for BYE (leaving session) RTCP packets. struct APPPacket Struct for APP (application specific) RTCP packets. struct FIRPacket Struct for Full Intra-frame Request (FIR) RTCP packet. struct NACKPacket Struct for Negative ACKnowledgements (NACK) RTCP packet. struct RTCPFixedHeader Fixed RTCP packet header. struct RTCPPacket Struct representing general RTCP packet headers as they are sent through the network.</p><h3>Public Member Functions</h3><pre><code>void setPathMTU (uint16 mtu)
uint16 getPathMTU ()</code></pre><h3>Protected Types</h3><p>enum { defaultPathMTU = 1500 }</p><h3>Protected Member Functions</h3><p>RTCPCompoundHandler (uint16 mtu=defaultPathMTU) ~RTCPCompoundHandler () bool checkCompoundRTCPHeader (size_t len) Perform RTCP compound packet header validity check as specified in draft-ietv-avt-rtp-new.</p><h3>Protected Attributes</h3><p>unsigned char * rtcpSendBuffer unsigned char * rtcpRecvBuffer</p><h3>Friends</h3><p>class RTCPSenderInfo class RTCPReceiverInfo</p><h2>Detailed Description</h2>
<p>low level structs and RTCP packet parsing and building methods.</p>
<p>Intended to be used, through inheritance, in RTCP management classes, such as <b>QueueRTCPManager</b>.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Member Enumeration Documentation</h2> <h3>anonymous enum [protected]</h3>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>defaultPathMTU </i></b></dt> 

</dl> <h2>Constructor &amp; Destructor Documentation</h2> <h3>RTCPCompoundHandler::RTCPCompoundHandler (uint16 mtu = <b>defaultPathMTU</b><b>)</b> [protected]<b></b></h3> <h3>RTCPCompoundHandler::~RTCPCompoundHandler () [protected]</h3> <h2>Member Function Documentation</h2> <h3>bool RTCPCompoundHandler::checkCompoundRTCPHeader (size_t len) [protected]</h3>
<p>Perform RTCP compound packet header validity check as specified in draft-ietv-avt-rtp-new. This method follows appendix A.2. Correct version, payload type, padding bit and length of every RTCP packet in the compound are verified.</p>

<p><b>Parameters</b></p>
<p><i>len</i> length of the RTCP compound packet in the reception buffer</p>
<p><b>Returns</b></p>
<p>whether the header is valid.</p> <h3>uint16 RTCPCompoundHandler::getPathMTU () [inline]</h3> <h3>void RTCPCompoundHandler::setPathMTU (uint16 mtu) [inline]</h3> <h2>Friends And Related Symbol Documentation</h2> <h3>friend class <b>RTCPReceiverInfo</b> [friend]</h3> <h3>friend class <b>RTCPSenderInfo</b> [friend]</h3> <h2>Member Data Documentation</h2> <h3>unsigned char* RTCPCompoundHandler::rtcpRecvBuffer [protected]</h3> <h3>unsigned char* RTCPCompoundHandler::rtcpSendBuffer [protected]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
