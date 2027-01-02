---
title: "RTCPReceiverInfo(3)"
name: "rtcpreceiverinfo"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcpreceiverinfo/"
description: "RTCPReceiverInfo – Report block information of SR/RR RTCP reports."
---

<p>RTCPReceiverInfo – Report block information of SR/RR RTCP reports.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rtcppkt.h&gt;</code></pre><h3>Public Member Functions</h3><p>RTCPReceiverInfo (void *ri) RTCPReceiverInfo (RTCPCompoundHandler::ReceiverInfo &amp;si) ~RTCPReceiverInfo () uint8 getFractionLost () const Get fraction of lost packets, as a number between 0 and 255. uint32 getCumulativePacketLost () const uint32 getExtendedSeqNum () const uint32 getJitter () const Get the statistical variance of the RTP data packets interarrival time. uint16 getLastSRNTPTimestampInt () const Get the integer part of the NTP timestamp of the last SR RTCP packet received from the source this receiver report refers to. uint16 getLastSRNTPTimestampFrac () const Get the fractional part of the NTP timestamp of the last SR RTCP packet received from the source this receiver report refers to. uint32 getDelayLastSR () const Get the delay between the last SR packet received and the transmission of this report.</p><h2>Detailed Description</h2>
<p>Report block information of SR/RR RTCP reports.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>RTCPReceiverInfo::RTCPReceiverInfo (void * ri) [inline]</h3> <h3>RTCPReceiverInfo::RTCPReceiverInfo (<b>RTCPCompoundHandler::ReceiverInfo</b> &amp; si) [inline]</h3> <h3>RTCPReceiverInfo::~RTCPReceiverInfo () [inline]</h3> <h2>Member Function Documentation</h2> <h3>uint32 RTCPReceiverInfo::getCumulativePacketLost () const [inline]</h3> <h3>uint32 RTCPReceiverInfo::getDelayLastSR () const [inline]</h3>
<p>Get the delay between the last SR packet received and the transmission of this report.</p>
<p><b>Returns</b></p>
<p>Delay, in units of 1/65536 seconds</p> <h3>uint32 RTCPReceiverInfo::getExtendedSeqNum () const [inline]</h3> <h3>uint8 RTCPReceiverInfo::getFractionLost () const [inline]</h3>
<p>Get fraction of lost packets, as a number between 0 and 255.</p> <h3>uint32 RTCPReceiverInfo::getJitter () const [inline]</h3>
<p>Get the statistical variance of the RTP data packets interarrival time.</p>
<p><b>Returns</b></p>
<p>Interarrival jitter, in timestamp units.</p> <h3>uint16 RTCPReceiverInfo::getLastSRNTPTimestampFrac () const [inline]</h3>
<p>Get the fractional part of the NTP timestamp of the last SR RTCP packet received from the source this receiver report refers to.</p> <h3>uint16 RTCPReceiverInfo::getLastSRNTPTimestampInt () const [inline]</h3>
<p>Get the integer part of the NTP timestamp of the last SR RTCP packet received from the source this receiver report refers to.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
