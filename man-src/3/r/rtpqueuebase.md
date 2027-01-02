---
title: "RTPQueueBase(3)"
name: "rtpqueuebase"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtpqueuebase/"
description: "RTPQueueBase – A virtual base class for RTP queue hierarchies."
---

<p>RTPQueueBase – A virtual base class for RTP queue hierarchies.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;queuebase.h&gt;</code></pre><p>Inherited by IncomingDataQueueBase [virtual], and OutgoingDataQueueBase [virtual].</p><h3>Public Member Functions</h3><p>bool setPayloadFormat (const PayloadFormat &amp;pf) Set the payload format in use, for timing and payload type identification purposes. uint32 getLocalSSRC () const uint32 getCurrentRTPClockRate () const Get the clock rate in RTP clock units (for instance, 8000 units per second for PCMU, or 90000 units per second for MP2T). PayloadType getCurrentPayloadType () const timeval getInitialTime () const</p><h3>Protected Member Functions</h3><pre><code>RTPQueueBase (uint32 *ssrc=NULL)
void setLocalSSRC (uint32 ssrc)
uint32 getLocalSSRCNetwork () const
virtual ~RTPQueueBase ()
virtual size_t dispatchBYE (const std::string &amp;)
A plugin point for posting of BYE messages. virtual void renewLocalSSRC ()</code></pre><h2>Detailed Description</h2>
<p>A virtual base class for RTP queue hierarchies.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>RTPQueueBase::RTPQueueBase (uint32 * ssrc = NULL) [protected]</h3>
<p><b>Parameters</b></p>
<p><i>ssrc</i> If not null, the local SSRC identifier for this session.</p> <h3>virtual RTPQueueBase::~RTPQueueBase () [inline], [protected], [virtual]</h3> <h2>Member Function Documentation</h2> <h3>virtual size_t RTPQueueBase::dispatchBYE (const std::string &amp; ) [inline], [protected], [virtual]</h3>
<p>A plugin point for posting of BYE messages.</p>
<p><b>Parameters</b></p>
<p><i>-</i> reason to leave the RTP session.</p>
<p><b>Returns</b></p>
<p>number of octets sent.</p>
<p>Reimplemented in <b>QueueRTCPManager</b>, <b>SingleThreadRTPSession&lt; RTPDataChannel, RTCPChannel, ServiceQueue &gt;</b>, <b>SingleThreadRTPSession&lt; SymmetricRTPChannel, SymmetricRTPChannel &gt;</b>, <b>TRTPSessionBase&lt; RTPDataChannel, RTCPChannel, ServiceQueue &gt;</b>, and <b>TRTPSessionBase&lt; DualRTPUDPIPv4Channel, DualRTPUDPIPv4Channel, AVPQueue &gt;</b>.</p> <h3><b>PayloadType</b> RTPQueueBase::getCurrentPayloadType () const [inline]</h3> <h3>uint32 RTPQueueBase::getCurrentRTPClockRate () const [inline]</h3>
<p>Get the clock rate in RTP clock units (for instance, 8000 units per second for PCMU, or 90000 units per second for MP2T). This value depends on what payload format has been selected using <b>setPayloadFormat()</b>.</p>

<p><b>Returns</b></p>
<p>clock rate in RTP clock units.</p>
<p><b>Examples</b> <br/> <b>ccrtptest.cpp</b>, <b>rtphello.cpp</b>, and <b>rtpsend.cpp</b>.</p> <h3>timeval RTPQueueBase::getInitialTime () const [inline]</h3> <h3>uint32 RTPQueueBase::getLocalSSRC () const [inline]</h3>
<p><b>Examples</b> <br/> <b>rtphello.cpp</b>, <b>rtplisten.cpp</b>, and <b>rtpsend.cpp</b>.</p> <h3>uint32 RTPQueueBase::getLocalSSRCNetwork () const [inline], [protected]</h3> <h3>virtual void RTPQueueBase::renewLocalSSRC () [inline], [protected], [virtual]</h3>
<p>Reimplemented in <b>IncomingDataQueue</b>, and <b>RTPDataQueue</b>.</p> <h3>void RTPQueueBase::setLocalSSRC (uint32 ssrc) [inline], [protected]</h3> <h3>bool RTPQueueBase::setPayloadFormat (const <b>PayloadFormat</b> &amp; pf) [inline]</h3>
<p>Set the payload format in use, for timing and payload type identification purposes.</p>
<p><b>Parameters</b></p>
<p><i>pf</i> payload format to use from now on.</p>
<p><b>Returns</b></p>
<p>whether the payload format has been successfully set.</p>
<p><b>Examples</b> <br/> <b>audiorx.cpp</b>, <b>audiotx.cpp</b>, <b>ccrtptest.cpp</b>, <b>rtpduphello.cpp</b>, <b>rtphello.cpp</b>, <b>rtplisten.cpp</b>, and <b>rtpsend.cpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
