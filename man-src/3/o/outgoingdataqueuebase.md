---
title: "OutgoingDataQueueBase(3)"
name: "outgoingdataqueuebase"
section: "3"
letter: "o"
url: "/docs/linux/man/3-outgoingdataqueuebase/"
description: "OutgoingDataQueueBase"
---

<p>OutgoingDataQueueBase</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;queuebase.h&gt;</code></pre><p>Inherits RTPQueueBase.</p><p>Inherited by OutgoingDataQueue.</p><h3>Public Member Functions</h3><pre><code>size_t getDefaultMaxSendSegmentSize ()
void setMaxSendSegmentSize (size_t size)
Set maximum payload segment size before fragmenting sends. size_t getMaxSendSegmentSize ()</code></pre><p>Public Member Functions inherited from RTPQueueBase bool setPayloadFormat (const PayloadFormat &amp;pf) Set the payload format in use, for timing and payload type identification purposes. uint32 getLocalSSRC () const uint32 getCurrentRTPClockRate () const Get the clock rate in RTP clock units (for instance, 8000 units per second for PCMU, or 90000 units per second for MP2T). PayloadType getCurrentPayloadType () const timeval getInitialTime () const</p><h3>Protected Member Functions</h3><pre><code>OutgoingDataQueueBase ()
virtual ~OutgoingDataQueueBase ()
Protected Member Functions inherited from RTPQueueBase
RTPQueueBase (uint32 *ssrc=NULL)
void setLocalSSRC (uint32 ssrc)
uint32 getLocalSSRCNetwork () const
virtual ~RTPQueueBase ()
virtual size_t dispatchBYE (const std::string &amp;)
A plugin point for posting of BYE messages. virtual void renewLocalSSRC ()</code></pre><h2>Detailed Description</h2>
<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>OutgoingDataQueueBase::OutgoingDataQueueBase () [protected]</h3> <h3>virtual OutgoingDataQueueBase::~OutgoingDataQueueBase () [inline], [protected], [virtual]</h3> <h2>Member Function Documentation</h2> <h3>size_t OutgoingDataQueueBase::getDefaultMaxSendSegmentSize () [inline]</h3> <h3>size_t OutgoingDataQueueBase::getMaxSendSegmentSize () [inline]</h3> <h3>void OutgoingDataQueueBase::setMaxSendSegmentSize (size_t size) [inline]</h3>
<p>Set maximum payload segment size before fragmenting sends.</p>
<p><b>Parameters</b></p>
<p><i>size</i> Maximum payload size.</p>
<p><b>Returns</b></p>
<p>Whether segment size was successfully set.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
