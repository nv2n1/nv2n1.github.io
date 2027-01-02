---
title: "SyncSource(3)"
name: "syncsource"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syncsource/"
description: "SyncSource – Synchronization source in an RTP session."
---

<p>SyncSource – Synchronization source in an RTP session.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sources.h&gt;</code></pre><h3>Public Types</h3><p>enum State { stateUnknown, statePrevalid, stateActive, stateInactive, stateLeaving } Synchronization source states during an RTP session.</p><h3>Public Member Functions</h3><p>SyncSource (uint32 ssrc) ~SyncSource () State getState () const bool isSender () const Whether this source sends RTP data packets. uint32 getID () const Participant * getParticipant () const Get the participant this synchronization source is asociated to. tpport_t getDataTransportPort () const tpport_t getControlTransportPort () const const InetAddress &amp; getNetworkAddress () const</p><h3>Protected Member Functions</h3><pre><code>SyncSource (const SyncSource &amp;source)
SyncSource &amp; operator= (const SyncSource &amp;source)</code></pre><h3>Friends</h3><p>class SyncSourceHandler</p><h2>Detailed Description</h2>
<p>Synchronization source in an RTP session.</p>
<p>Each synchronization source in an RTP session is identified by a 32-bit numeric SSRC identifier. Each <b>SyncSource</b> object is related to a <b>Participant</b> object, which can be retrieved through the <b>getParticipant()</b> method.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p>
<p><b>Examples</b> <br/> <b>rtplisten.cpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum <b>SyncSource::State</b></h3>
<p>Synchronization source states during an RTP session. In general, new synchronization sources are not considered valid until multiple valid data packets or a valid RTCP compound packet has been received from the new source (</p>
<p><b>See also</b></p>
<p><b>IncomingDataQueue::setMinValidPacketSequence()</b>). Thus, the source will probably be in <b>statePrevalid</b> before reaching one of the two states that indicate a valid source: <b>stateActive</b> and <b>stateInactive</b>.</p>
<p>A valid participant is in stateActive state if RTP and/or RTCP packets are currently being received from it. If, after a small number of RTCP report intervals (see <b>IncomingDataQueue::setSourceExpirationPeriod()</b> ), no packets are received, it will reach the stateInactive state. If, after a small number of RTCP report intervals, no packet is received from an inactive source, it will be deleted.</p>

<p>If RTCP is being used, after receiving a BYE RTCP packet from a synchronization source, it will reach the stateLeaving state and will be deleted after a delay (see <b>QueueRTCPManager::setLeavingDelay()</b>).</p>

<p>Sources in statePrevalid and stateLeaving are not counted for the number of session members estimation.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>stateUnknown </i></b></dt> 
<dd>No valid packet has been received.</dd> 
<dt><b><i>statePrevalid </i></b></dt> 
<dd>Some packets have been.</dd> 
<dt><b><i>stateActive </i></b></dt> 
<dd>received, but source validity not yet guaranteed. We currently receive packets</dd> 
<dt><b><i>stateInactive </i></b></dt> 
<dd>(data or control) from this source. Was active in the near past but</dd> 
<dt><b><i>stateLeaving </i></b></dt> 
<dd>no packet from this source has been received lately. An RTCP BYE has been received from the source.</dd>
</dl> <h2>Constructor &amp; Destructor Documentation</h2> <h3>SyncSource::SyncSource (uint32 ssrc)</h3>
<p><b>Parameters</b></p>
<p><i>ssrc</i> SSRC identifier of the source, unique in each session.</p> <h3>SyncSource::~SyncSource ()</h3> <h3>SyncSource::SyncSource (const <b>SyncSource</b> &amp; source) [protected]</h3>
<p><b>Parameters</b></p>
<p><i>source</i> The RTPSource object being copied</p> <h2>Member Function Documentation</h2> <h3>tpport_t SyncSource::getControlTransportPort () const [inline]</h3>
<p><b>Examples</b> <br/> <b>ccrtptest.cpp</b>, and <b>rtplisten.cpp</b>.</p> <h3>tpport_t SyncSource::getDataTransportPort () const [inline]</h3>
<p><b>Examples</b> <br/> <b>ccrtptest.cpp</b>, and <b>rtplisten.cpp</b>.</p> <h3>uint32 SyncSource::getID () const [inline]</h3>
<p><b>Examples</b> <br/> <b>ccrtptest.cpp</b>, and <b>rtplisten.cpp</b>.</p> <h3>const InetAddress &amp; SyncSource::getNetworkAddress () const [inline]</h3>
<p><b>Examples</b> <br/> <b>ccrtptest.cpp</b>, and <b>rtplisten.cpp</b>.</p> <h3><b>Participant</b> * SyncSource::getParticipant () const [inline]</h3>
<p>Get the participant this synchronization source is asociated to.</p>
<p><b>Return values</b></p>
<p><i>NULL</i> if the stack has not been yet able to identify the participant this source is associated to.</p>
<p><b>Examples</b> <br/> <b>ccrtptest.cpp</b>, and <b>rtplisten.cpp</b>.</p> <h3><b>State</b> SyncSource::getState () const [inline]</h3> <h3>bool SyncSource::isSender () const [inline]</h3>
<p>Whether this source sends RTP data packets.</p>
<p><b>Examples</b> <br/> <b>ccrtptest.cpp</b>.</p> <h3><b>SyncSource</b> &amp; SyncSource::operator= (const <b>SyncSource</b> &amp; source) [protected]</h3> <h2>Friends And Related Symbol Documentation</h2> <h3>friend class <b>SyncSourceHandler</b> [friend]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
