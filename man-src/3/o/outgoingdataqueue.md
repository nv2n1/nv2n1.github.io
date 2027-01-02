---
title: "OutgoingDataQueue(3)"
name: "outgoingdataqueue"
section: "3"
letter: "o"
url: "/docs/linux/man/3-outgoingdataqueue/"
description: "OutgoingDataQueue – A generic outgoing RTP data queue supporting multiple destinations."
---

<p>OutgoingDataQueue – A generic outgoing RTP data queue supporting multiple destinations.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;oqueue.h&gt;</code></pre><p>Inherits OutgoingDataQueueBase, and DestinationListHandler.</p><p>Inherited by RTPDataQueue.</p><h3>Classes</h3><p>struct OutgoingRTPPktLink</p><h3>Public Member Functions</h3><p>bool addDestination (const InetHostAddress &amp;ia, tpport_t dataPort=DefaultRTPDataPort, tpport_t controlPort=0) bool addDestination (const InetMcastAddress &amp;ia, tpport_t dataPort=DefaultRTPDataPort, tpport_t controlPort=0) bool forgetDestination (const InetHostAddress &amp;ia, tpport_t dataPort=DefaultRTPDataPort, tpport_t controlPort=0) bool forgetDestination (const InetMcastAddress &amp;ia, tpport_t dataPort=DefaultRTPDataPort, tpport_t controlPort=0) void addContributor (uint32 csrc) Add csrc as the CSRC identifier of a new contributor. bool removeContributor (uint32 csrc) Remove CSRC from the list of contributors. bool isSending () const Determine if outgoing packets are waiting to send. void putData (uint32 stamp, const unsigned char *data=NULL, size_t len=0) This is used to create a data packet in the send queue. void sendImmediate (uint32 stamp, const unsigned char *data=NULL, size_t len=0) This is used to create a data packet and send it immediately. void setPadding (uint8 paddinglen) Set padding. void setMark (bool mark) Set marker bit for the packet in which the next data provided will be send. bool getMark () const Get whether the mark bit will be set in the next packet. size_t setPartial (uint32 timestamp, unsigned char *data, size_t offset, size_t max) Set partial data for an already queued packet. microtimeout_t getDefaultSchedulingTimeout () const void setSchedulingTimeout (microtimeout_t to) Set the default scheduling timeout to use when no data packets are waiting to be sent. microtimeout_t getDefaultExpireTimeout () const void setExpireTimeout (microtimeout_t to) Set the expired"timerforexpiringpacketspendinginthesendqueuewhichhavegoneunsentandarealreadytoo latetobesentnow. microtimeout_t getExpireTimeout () const uint32 getSendPacketCount () const Get the total number of packets sent so far. uint32 getSendOctetCount () const Get the total number of octets (payload only) sent so far. uint16 getSequenceNumber () const Get the sequence number of the next outgoing packet. void setOutQueueCryptoContext (CryptoContext *cc) Set output queue CryptoContext. void removeOutQueueCryptoContext (CryptoContext *cc) Remove output queue CryptoContext. CryptoContext * getOutQueueCryptoContext (uint32 ssrc) Get an output queue CryptoContext identified by SSRC.</p><pre><code>Public Member Functions inherited from OutgoingDataQueueBase
size_t getDefaultMaxSendSegmentSize ()
void setMaxSendSegmentSize (size_t size)
Set maximum payload segment size before fragmenting sends. size_t getMaxSendSegmentSize ()</code></pre><p>Public Member Functions inherited from RTPQueueBase bool setPayloadFormat (const PayloadFormat &amp;pf) Set the payload format in use, for timing and payload type identification purposes. uint32 getLocalSSRC () const uint32 getCurrentRTPClockRate () const Get the clock rate in RTP clock units (for instance, 8000 units per second for PCMU, or 90000 units per second for MP2T). PayloadType getCurrentPayloadType () const timeval getInitialTime () const</p><h3>Protected Member Functions</h3><pre><code>OutgoingDataQueue ()
virtual ~OutgoingDataQueue ()
void dispatchImmediate (OutgoingRTPPkt *packet)
This is used to write the RTP data packet to one or more destinations. microtimeout_t getSchedulingTimeout ()
This computes the timeout period for scheduling transmission of the next packet at the head"ofthesendbuffer. size_t dispatchDataPacket ()
This function is used by the service thread to process the next outgoing packet pending in the sending queue. void setNextSeqNum (uint32 seqNum)
For thoses cases in which the application requires a method to set the sequence number for the outgoing stream (such as for implementing the RTSP PLAY command). uint32 getCurrentSeqNum (void)
void setInitialTimestamp (uint32 ts)
uint32 getInitialTimestamp ()
void purgeOutgoingQueue ()
virtual void setControlPeer (const InetAddress &amp;host, tpport_t port)
Protected Member Functions inherited from OutgoingDataQueueBase
OutgoingDataQueueBase ()
virtual ~OutgoingDataQueueBase ()
Protected Member Functions inherited from RTPQueueBase
RTPQueueBase (uint32 *ssrc=NULL)
void setLocalSSRC (uint32 ssrc)
uint32 getLocalSSRCNetwork () const
virtual ~RTPQueueBase ()
virtual size_t dispatchBYE (const std::string &amp;)
A plugin point for posting of BYE messages. virtual void renewLocalSSRC ()</code></pre><p>Protected Member Functions inherited from DestinationListHandler void writeLockDestinationList () const bool addDestinationToList (const InetAddress &amp;ia, tpport_t data, tpport_t control) Locks the object before modifying it. bool removeDestinationFromList (const InetAddress &amp;ia, tpport_t dataPort, tpport_t controlPort) Locks the object before modifying it. DestinationListHandler () ~DestinationListHandler () bool isSingleDestination () const Get whether there is only a destination in the list. TransportAddress * getFirstDestination () const void lockDestinationList () const void unlockDestinationList () const</p><h3>Protected Attributes</h3><p>Mutex cryptoMutex std::list&lt; CryptoContext * &gt; cryptoContexts</p><p>Protected Attributes inherited from DestinationListHandler std::list&lt; TransportAddress * &gt; destList</p><h2>Detailed Description</h2>
<p>A generic outgoing RTP data queue supporting multiple destinations.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>OutgoingDataQueue::OutgoingDataQueue () [protected]</h3> <h3>virtual OutgoingDataQueue::~OutgoingDataQueue () [inline], [protected], [virtual]</h3> <h2>Member Function Documentation</h2> <h3>void OutgoingDataQueue::addContributor (uint32 csrc)</h3>
<p>Add csrc as the CSRC identifier of a new contributor. This method adds the CSRC identifier to a list of contributors that will be inserted in every packet enqueued from now on.</p> <h3>bool OutgoingDataQueue::addDestination (const InetHostAddress &amp; ia, tpport_t dataPort = <b>DefaultRTPDataPort</b><b>, tpport_t controlPort = </b>0<b>)</b></h3>
<p><b>Examples</b> <br/> <b>audiorx.cpp</b>, <b>audiotx.cpp</b>, <b>rtphello.cpp</b>, and <b>rtpsend.cpp</b>.</p> <h3>bool OutgoingDataQueue::addDestination (const InetMcastAddress &amp; ia, tpport_t dataPort = <b>DefaultRTPDataPort</b><b>, tpport_t controlPort = </b>0<b>)</b></h3> <h3>size_t OutgoingDataQueue::dispatchDataPacket () [protected]</h3>
<p>This function is used by the service thread to process the next outgoing packet pending in the sending queue.</p>
<p><b>Returns</b></p>
<p>number of bytes sent. 0 if silent, &lt;0 if error.</p> <h3>void OutgoingDataQueue::dispatchImmediate (<b>OutgoingRTPPkt</b> * packet) [protected]</h3>
<p>This is used to write the RTP data packet to one or more destinations. It is used by both sendImmediate and by dispatchDataPacket.</p>

<p><b>Parameters</b></p>
<p><i>RTP</i> packet to send.</p> <h3>bool OutgoingDataQueue::forgetDestination (const InetHostAddress &amp; ia, tpport_t dataPort = <b>DefaultRTPDataPort</b><b>, tpport_t controlPort = </b>0<b>)</b></h3> <h3>bool OutgoingDataQueue::forgetDestination (const InetMcastAddress &amp; ia, tpport_t dataPort = <b>DefaultRTPDataPort</b><b>, tpport_t controlPort = </b>0<b>)</b></h3> <h3>uint32 OutgoingDataQueue::getCurrentSeqNum (void ) [inline], [protected]</h3> <h3><b>microtimeout_t</b> OutgoingDataQueue::getDefaultExpireTimeout () const [inline]</h3> <h3><b>microtimeout_t</b> OutgoingDataQueue::getDefaultSchedulingTimeout () const [inline]</h3> <h3><b>microtimeout_t</b> OutgoingDataQueue::getExpireTimeout () const [inline]</h3> <h3>uint32 OutgoingDataQueue::getInitialTimestamp () [inline], [protected]</h3> <h3>bool OutgoingDataQueue::getMark () const [inline]</h3>
<p>Get whether the mark bit will be set in the next packet.</p> <h3><b>CryptoContext</b> * OutgoingDataQueue::getOutQueueCryptoContext (uint32 ssrc)</h3>
<p>Get an output queue <b>CryptoContext</b> identified by SSRC.</p>
<p><b>Parameters</b></p>
<p><i>ssrc</i> Request <b>CryptoContext</b> for this incoming SSRC</p>
<p><b>Returns</b></p>
<p>Pointer to <b>CryptoContext</b> of the SSRC of NULL if no context available for this SSRC.</p> <h3><b>microtimeout_t</b> OutgoingDataQueue::getSchedulingTimeout () [protected]</h3>
<p>This computes the timeout period for scheduling transmission of the next packet at the &quot;head&quot; of the send buffer. If no packets are waiting, a default timeout is used. This actually forms the &quot;isPending()&quot; timeout of the rtp receiver in the service thread.</p>

<p><b>Returns</b></p>
<p>timeout until next packet is scheduled to send.</p> <h3>uint32 OutgoingDataQueue::getSendOctetCount () const [inline]</h3>
<p>Get the total number of octets (payload only) sent so far.</p>
<p><b>Returns</b></p>
<p>total number of payload octets sent in RTP packets.</p> <h3>uint32 OutgoingDataQueue::getSendPacketCount () const [inline]</h3>
<p>Get the total number of packets sent so far.</p>
<p><b>Returns</b></p>
<p>total number of packets sent</p> <h3>uint16 OutgoingDataQueue::getSequenceNumber () const [inline]</h3>
<p>Get the sequence number of the next outgoing packet.</p>
<p><b>Returns</b></p>
<p>the 16 bit sequence number.</p> <h3>bool OutgoingDataQueue::isSending () const</h3>
<p>Determine if outgoing packets are waiting to send.</p>
<p><b>Returns</b></p>
<p>true if there are packets waiting to be send.</p> <h3>void OutgoingDataQueue::purgeOutgoingQueue () [protected]</h3> <h3>void OutgoingDataQueue::putData (uint32 stamp, const unsigned char * data = NULL, size_t len = 0)</h3>
<p>This is used to create a data packet in the send queue. Sometimes a &quot;NULL&quot; or empty packet will be used instead, and these are known as &quot;silent&quot; packets. &quot;Silent&quot; packets are used simply to &quot;push&quot; the scheduler along more accurately by giving the appearance that a next packet is waiting to be sent and to provide a valid timestamp for that packet.</p>

<p><b>Parameters</b></p>
<p><i>stamp</i> Timestamp for expected send time of packet.
<br/>
<i>data</i> Value or NULL if special &quot;silent&quot; packet.
<br/>
<i>len</i> May be 0 to indicate a default by payload type.</p>
<p><b>Examples</b> <br/> <b>audiotx.cpp</b>, <b>ccrtptest.cpp</b>, <b>rtpduphello.cpp</b>, <b>rtphello.cpp</b>, and <b>rtpsend.cpp</b>.</p> <h3>bool OutgoingDataQueue::removeContributor (uint32 csrc)</h3>
<p>Remove CSRC from the list of contributors.</p> <h3>void OutgoingDataQueue::removeOutQueueCryptoContext (<b>CryptoContext</b> * cc)</h3>
<p>Remove output queue <b>CryptoContext</b>. The endQueue method (provided by RTPQueue) also deletes all registered CryptoContexts.</p>

<p><b>Parameters</b></p>
<p><i>cc</i> Pointer to initialized <b>CryptoContext</b> to remove.</p> <h3>void OutgoingDataQueue::sendImmediate (uint32 stamp, const unsigned char * data = NULL, size_t len = 0)</h3>
<p>This is used to create a data packet and send it immediately. Sometimes a &quot;NULL&quot; or empty packet will be used instead, and these are known as &quot;silent&quot; packets. &quot;Silent&quot; packets are used simply to &quot;push&quot; the scheduler along more accurately by giving the appearance that a next packet is waiting to be sent and to provide a valid timestamp for that packet.</p>

<p><b>Parameters</b></p>
<p><i>stamp</i> Timestamp immediate send time of packet.
<br/>
<i>data</i> Value or NULL if special &quot;silent&quot; packet.
<br/>
<i>len</i> May be 0 to indicate a default by payload type.</p> <h3>virtual void OutgoingDataQueue::setControlPeer (const InetAddress &amp; host, tpport_t port) [inline], [protected], [virtual]</h3>
<p>Reimplemented in <b>RTPDuplex</b>, <b>TRTPSessionBase&lt; RTPDataChannel, RTCPChannel, ServiceQueue &gt;</b>, and <b>TRTPSessionBase&lt; DualRTPUDPIPv4Channel, DualRTPUDPIPv4Channel, AVPQueue &gt;</b>.</p> <h3>void OutgoingDataQueue::setExpireTimeout (<b>microtimeout_t</b> to) [inline]</h3>
<p>Set the &quot;expired&quot; timer for expiring packets pending in the send queue which have gone unsent and are already &quot;too late&quot; to be sent now.</p>
<p><b>Parameters</b></p>
<p><i>to</i> timeout to expire unsent packets in milliseconds.</p>
<p><b>Examples</b> <br/> <b>ccrtptest.cpp</b>, <b>rtpduphello.cpp</b>, <b>rtphello.cpp</b>, <b>rtplisten.cpp</b>, and <b>rtpsend.cpp</b>.</p> <h3>void OutgoingDataQueue::setInitialTimestamp (uint32 ts) [inline], [protected]</h3> <h3>void OutgoingDataQueue::setMark (bool mark) [inline]</h3>
<p>Set marker bit for the packet in which the next data provided will be send. When transmitting audio, should be set for the first packet of a talk spurt. When transmitting video, should be set for the last packet for a video frame.</p>

<p><b>Parameters</b></p>
<p><i>mark</i> Marker bit value for next packet.</p> <h3>void OutgoingDataQueue::setNextSeqNum (uint32 seqNum) [inline], [protected]</h3>
<p>For thoses cases in which the application requires a method to set the sequence number for the outgoing stream (such as for implementing the RTSP PLAY command).</p>
<p><b>Parameters</b></p>
<p><i>seqNum</i> next sequence number to be used for outgoing packets.</p> <h3>void OutgoingDataQueue::setOutQueueCryptoContext (<b>CryptoContext</b> * cc)</h3>
<p>Set output queue <b>CryptoContext</b>. The endQueue method (provided by RTPQueue) deletes all registered CryptoContexts.</p>

<p><b>Parameters</b></p>
<p><i>cc</i> Pointer to initialized <b>CryptoContext</b>.</p> <h3>void OutgoingDataQueue::setPadding (uint8 paddinglen) [inline]</h3>
<p>Set padding. All outgoing packets will be transparently padded to a multiple of paddinglen.</p>

<p><b>Parameters</b></p>
<p><i>paddinglen</i> pad packets to a length multiple of paddinglen.</p> <h3>size_t OutgoingDataQueue::setPartial (uint32 timestamp, unsigned char * data, size_t offset, size_t max)</h3>
<p>Set partial data for an already queued packet. This is often used for multichannel data.</p>

<p><b>Parameters</b></p>
<p><i>timestamp</i> Timestamp of packet.
<br/>
<i>data</i> Buffer to copy from.
<br/>
<i>offset</i> Offset to copy from.
<br/>
<i>max</i> Maximum data size.</p>
<p><b>Returns</b></p>
<p>Number of packet data bytes set.</p> <h3>void OutgoingDataQueue::setSchedulingTimeout (<b>microtimeout_t</b> to) [inline]</h3>
<p>Set the default scheduling timeout to use when no data packets are waiting to be sent.</p>
<p><b>Parameters</b></p>
<p><i>to</i> timeout in milliseconds.</p>
<p><b>Examples</b> <br/> <b>audiorx.cpp</b>, <b>audiotx.cpp</b>, <b>ccrtptest.cpp</b>, <b>rtpduphello.cpp</b>, <b>rtphello.cpp</b>, and <b>rtpsend.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>bool OutgoingDataQueue::complete</h3> <h3>std::list&lt;<b>CryptoContext</b> *&gt; OutgoingDataQueue::cryptoContexts [protected]</h3> <h3>Mutex OutgoingDataQueue::cryptoMutex [mutable], [protected]</h3> <h3>bool OutgoingDataQueue::marked</h3> <h3>uint32 OutgoingDataQueue::octetCount</h3> <h3>timeval OutgoingDataQueue::overflowTime</h3> <h3>uint32 OutgoingDataQueue::packetCount</h3> <h3>uint8 OutgoingDataQueue::paddinglen</h3> <h3>uint16 OutgoingDataQueue::sendCC</h3> <h3>uint16 OutgoingDataQueue::sendSeq</h3> <h3>uint32 OutgoingDataQueue::sendSources[16]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
