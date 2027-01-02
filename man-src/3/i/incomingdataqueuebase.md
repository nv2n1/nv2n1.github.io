---
title: "IncomingDataQueueBase(3)"
name: "incomingdataqueuebase"
section: "3"
letter: "i"
url: "/docs/linux/man/3-incomingdataqueuebase/"
description: "IncomingDataQueueBase"
---

<p>IncomingDataQueueBase</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;queuebase.h&gt;</code></pre><p>Inherits RTPQueueBase.</p><p>Inherited by IncomingDataQueue.</p><h3>Public Member Functions</h3><pre><code>size_t getDefaultMaxRecvPacketSize () const
size_t getMaxRecvPacketSize () const
void setMaxRecvPacketSize (size_t maxsize)</code></pre><p>Public Member Functions inherited from RTPQueueBase bool setPayloadFormat (const PayloadFormat &amp;pf) Set the payload format in use, for timing and payload type identification purposes. uint32 getLocalSSRC () const uint32 getCurrentRTPClockRate () const Get the clock rate in RTP clock units (for instance, 8000 units per second for PCMU, or 90000 units per second for MP2T). PayloadType getCurrentPayloadType () const timeval getInitialTime () const</p><h3>Protected Member Functions</h3><pre><code>IncomingDataQueueBase ()
virtual ~IncomingDataQueueBase ()
Protected Member Functions inherited from RTPQueueBase
RTPQueueBase (uint32 *ssrc=NULL)
void setLocalSSRC (uint32 ssrc)
uint32 getLocalSSRCNetwork () const
virtual ~RTPQueueBase ()
virtual size_t dispatchBYE (const std::string &amp;)
A plugin point for posting of BYE messages. virtual void renewLocalSSRC ()</code></pre><h2>Detailed Description</h2>
<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>IncomingDataQueueBase::IncomingDataQueueBase () [inline], [protected]</h3> <h3>virtual IncomingDataQueueBase::~IncomingDataQueueBase () [inline], [protected], [virtual]</h3> <h2>Member Function Documentation</h2> <h3>size_t IncomingDataQueueBase::getDefaultMaxRecvPacketSize () const [inline]</h3> <h3>size_t IncomingDataQueueBase::getMaxRecvPacketSize () const [inline]</h3> <h3>void IncomingDataQueueBase::setMaxRecvPacketSize (size_t maxsize) [inline]</h3>
<p><b>Parameters</b></p>
<p><i>maxsize</i> maximum length of received RTP data packets, in octets. Defaults to the value returned by <b>getDefaultMaxRecvPacketSize()</b>.</p>
<p><b>Note</b></p>
<p>This method sets a filter for incoming packets. Setting higher values does not necessarily imply higher memory usage (this method does not set any buffer size).</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
