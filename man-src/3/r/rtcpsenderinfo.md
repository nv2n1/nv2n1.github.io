---
title: "RTCPSenderInfo(3)"
name: "rtcpsenderinfo"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcpsenderinfo/"
description: "RTCPSenderInfo – Sender block information of SR RTCP reports."
---

<p>RTCPSenderInfo – Sender block information of SR RTCP reports.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rtcppkt.h&gt;</code></pre><h3>Public Member Functions</h3><p>RTCPSenderInfo (void *si) RTCPSenderInfo (RTCPCompoundHandler::SenderInfo &amp;si) ~RTCPSenderInfo () uint32 getNTPTimestampInt () const Get integer part of the NTP timestamp of this packet. uint32 getNTPTimestampFrac () const Get fractional part of the NTP timestamp of this packet. uint32 getRTPTimestamp () const uint32 getPacketCount () const Get count of sent data packets. uint32 getOctetCount () const</p><h2>Detailed Description</h2>
<p>Sender block information of SR RTCP reports.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>RTCPSenderInfo::RTCPSenderInfo (void * si) [inline]</h3> <h3>RTCPSenderInfo::RTCPSenderInfo (<b>RTCPCompoundHandler::SenderInfo</b> &amp; si) [inline]</h3> <h3>RTCPSenderInfo::~RTCPSenderInfo () [inline]</h3> <h2>Member Function Documentation</h2> <h3>uint32 RTCPSenderInfo::getNTPTimestampFrac () const [inline]</h3>
<p>Get fractional part of the NTP timestamp of this packet.</p>
<p><b>See also</b></p>
<p><b>NTP2Timeval</b></p> <h3>uint32 RTCPSenderInfo::getNTPTimestampInt () const [inline]</h3>
<p>Get integer part of the NTP timestamp of this packet.</p>
<p><b>See also</b></p>
<p><b>NTP2Timeval</b></p> <h3>uint32 RTCPSenderInfo::getOctetCount () const [inline]</h3> <h3>uint32 RTCPSenderInfo::getPacketCount () const [inline]</h3>
<p>Get count of sent data packets.</p> <h3>uint32 RTCPSenderInfo::getRTPTimestamp () const [inline]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
