---
title: "IncomingDataQueue(3)"
name: "incomingdataqueue"
section: "3"
letter: "i"
url: "/docs/linux/man/3-incomingdataqueue/"
description: "IncomingDataQueue – Queue for incoming RTP data packets in an RTP session."
---

<p>IncomingDataQueue – Queue for incoming RTP data packets in an RTP session.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iqueue.h&gt;</code></pre><p>Inherits IncomingDataQueueBase, and MembershipBookkeeping.</p><p>Inherited by RTPDataQueue.</p><h3>Classes</h3><p>class SyncSourcesIterator iterator through the list of synchronizations sources in this session</p><h3>Public Member Functions</h3><p>SyncSourcesIterator begin () SyncSourcesIterator end () const AppDataUnit * getData (uint32 stamp, const SyncSource *src=NULL) Retreive data from a specific timestamped packet if such a packet is currently available in the receive buffer. bool isWaiting (const SyncSource *src=NULL) const Determine if packets are waiting in the reception queue. uint32 getFirstTimestamp (const SyncSource *src=NULL) const Get timestamp of first packet waiting in the queue. void setMinValidPacketSequence (uint8 packets) When receiving packets from a new source, it may be convenient to reject a first few packets before we are really sure the source is valid. uint8 getDefaultMinValidPacketSequence () const uint8 getMinValidPacketSequence () const Get the minimun number of consecutive packets that must be received from a source before accepting its data packets. void setMaxPacketMisorder (uint16 packets) uint16 getDefaultMaxPacketMisorder () const uint16 getMaxPacketMisorder () const void setMaxPacketDropout (uint16 packets) It also prevents packets sent after a restart of the source being immediately accepted. uint16 getDefaultMaxPacketDropout () const uint16 getMaxPacketDropout () const void setInQueueCryptoContext (CryptoContext *cc) Set input queue CryptoContext. void removeInQueueCryptoContext (CryptoContext *cc) Remove input queue CryptoContext. CryptoContext * getInQueueCryptoContext (uint32 ssrc) Get an input queue CryptoContext identified by SSRC.</p><pre><code>Public Member Functions inherited from IncomingDataQueueBase
size_t getDefaultMaxRecvPacketSize () const
size_t getMaxRecvPacketSize () const
void setMaxRecvPacketSize (size_t maxsize)</code></pre><p>Public Member Functions inherited from RTPQueueBase bool setPayloadFormat (const PayloadFormat &amp;pf) Set the payload format in use, for timing and payload type identification purposes. uint32 getLocalSSRC () const uint32 getCurrentRTPClockRate () const Get the clock rate in RTP clock units (for instance, 8000 units per second for PCMU, or 90000 units per second for MP2T). PayloadType getCurrentPayloadType () const timeval getInitialTime () const</p><h3>Static Public Member Functions</h3><pre><code>static size_t getDefaultMembersSize ()</code></pre><h3>Protected Member Functions</h3><p>IncomingDataQueue (uint32 size) virtual ~IncomingDataQueue () bool checkSSRCInIncomingRTPPkt (SyncSourceLink &amp;sourceLink, bool is_new, InetAddress &amp;na, tpport_t tp) Apply collision and loop detection and correction algorithm when receiving RTP data packets. void setSourceExpirationPeriod (uint8 intervals) Set the number of RTCP intervals that the stack will wait to change the state of a source from stateActive to stateInactive, or to delete the source after being in stateInactive. virtual size_t takeInDataPacket () This function is used by the service thread to process the next incoming packet and place it in the receive list. void renewLocalSSRC () IncomingDataQueue::IncomingRTPPktLink * getWaiting (uint32 timestamp, const SyncSource *src=NULL) This is used to fetch a packet in the receive queue and to expire packets older than the current timestamp. bool recordReception (SyncSourceLink &amp;srcLink, const IncomingRTPPkt &amp;pkt, const timeval recvtime) Log reception of a new RTP packet from this source. void recordExtraction (const IncomingRTPPkt &amp;pkt) Log extraction of a packet from this source from the scheduled reception queue. void purgeIncomingQueue () virtual void onNewSyncSource (const SyncSource &amp;) Virtual called when a new synchronization source has joined the session. virtual bool onRTPPacketRecv (IncomingRTPPkt &amp;) A virtual function to support parsing of arriving packets to determine if they should be kept in the queue and to dispatch events. virtual void onExpireRecv (IncomingRTPPkt &amp;) A hook to filter packets in the receive queue that are being expired. virtual bool onSRTPPacketError (IncomingRTPPkt &amp;pkt, int32 errorCode) A hook that gets called if the decoding of an incoming SRTP was erroneous. virtual bool end2EndDelayed (IncomingRTPPktLink &amp;) bool insertRecvPacket (IncomingRTPPktLink *packetLink) Insert a just received packet in the queue (both general and source specific queues). virtual size_t recvData (unsigned char *buffer, size_t length, InetHostAddress &amp;host, tpport_t &amp;port)=0 This function performs the physical I/O for reading a packet from the source. virtual size_t getNextDataPacketSize () const =0</p><pre><code>Protected Member Functions inherited from IncomingDataQueueBase
IncomingDataQueueBase ()
virtual ~IncomingDataQueueBase ()</code></pre><p>Protected Member Functions inherited from RTPQueueBase RTPQueueBase (uint32 *ssrc=NULL) void setLocalSSRC (uint32 ssrc) uint32 getLocalSSRCNetwork () const virtual ~RTPQueueBase () virtual size_t dispatchBYE (const std::string &amp;) A plugin point for posting of BYE messages.</p><pre><code>Protected Member Functions inherited from MembershipBookkeeping
MembershipBookkeeping (uint32 initialSize=defaultMembersHashSize)
The initial size is a hint to allocate the resources needed in order to keep the members' identifiers and associated information. virtual ~MembershipBookkeeping ()
Purges all RTPSource structures created during the session, as well as the hash table and the list of sources. SyncSourceLink * getLink (const SyncSource &amp;source) const
bool isMine (const SyncSource &amp;source) const
Get whether a synchronization source is recorded in this membership controller. bool isRegistered (uint32 ssrc)
Returns whether there is already a synchronizacion source with ssrc"SSRCidentifier. SyncSourceLink * getSourceBySSRC (uint32 ssrc, bool &amp;created)
Get the description of a source by its ssrc identifier. bool BYESource (uint32 ssrc)
Mark the source identified by ssrc as having sent a BYE packet. bool removeSource (uint32 ssrc)
Remove the description of the source identified by ssrc. SyncSourceLink * getFirst ()
SyncSourceLink * getLast ()
uint32 getMembersCount ()
void setMembersCount (uint32 n)
uint32 getSendersCount ()
size_t getDefaultMembersHashSize ()
Protected Member Functions inherited from SyncSourceHandler
SyncSourceHandler ()
virtual ~SyncSourceHandler ()
void * getLink (const SyncSource &amp;source) const
This requires SyncSource - SyncSourceHandler friendship. void setLink (SyncSource &amp;source, void *link)
void setParticipant (SyncSource &amp;source, Participant &amp;p)
void setState (SyncSource &amp;source, SyncSource::State ns)
void setSender (SyncSource &amp;source, bool active)
void setDataTransportPort (SyncSource &amp;source, tpport_t p)
void setControlTransportPort (SyncSource &amp;source, tpport_t p)
void setNetworkAddress (SyncSource &amp;source, InetAddress addr)
Protected Member Functions inherited from ParticipantHandler
ParticipantHandler ()
virtual ~ParticipantHandler ()
void setSDESItem (Participant *part, SDESItemType item, const std::string &amp;val)
void setPRIVPrefix (Participant *part, const std::string val)
Protected Member Functions inherited from ApplicationHandler
ApplicationHandler ()
virtual ~ApplicationHandler ()
void addParticipant (RTPApplication &amp;app, Participant &amp;part)
void removeParticipant (RTPApplication &amp;app, RTPApplication::ParticipantLink *pl)
Protected Member Functions inherited from ConflictHandler
ConflictHandler ()
virtual ~ConflictHandler ()
ConflictingTransportAddress * searchDataConflict (InetAddress na, tpport_t dtp)
ConflictingTransportAddress * searchControlConflict (InetAddress na, tpport_t ctp)
void updateConflict (ConflictingTransportAddress &amp;ca)
void addConflict (const InetAddress &amp;na, tpport_t dtp, tpport_t ctp)</code></pre><h3>Protected Attributes</h3><p>ThreadLock recvLock IncomingRTPPktLink * recvFirst IncomingRTPPktLink * recvLast uint8 minValidPacketSequence uint16 maxPacketMisorder uint16 maxPacketDropout uint8 sourceExpirationPeriod Mutex cryptoMutex std::list&lt; CryptoContext * &gt; cryptoContexts</p><p>Protected Attributes inherited from ConflictHandler ConflictingTransportAddress * firstConflict ConflictingTransportAddress * lastConflict</p><h3>Static Protected Attributes</h3><p>static const uint8 defaultMinValidPacketSequence static const uint16 defaultMaxPacketMisorder static const uint16 defaultMaxPacketDropout static const size_t defaultMembersSize</p><p>Static Protected Attributes inherited from MembershipBookkeeping static const size_t defaultMembersHashSize static const uint32 SEQNUMMOD</p><h2>Detailed Description</h2>
<p>Queue for incoming RTP data packets in an RTP session.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>IncomingDataQueue::IncomingDataQueue (uint32 size) [protected]</h3>
<p><b>Parameters</b></p>
<p><i>size</i> initial size of the membership table.</p> <h3>virtual IncomingDataQueue::~IncomingDataQueue () [inline], [protected], [virtual]</h3> <h2>Member Function Documentation</h2> <h3><b>SyncSourcesIterator</b> IncomingDataQueue::begin () [inline]</h3> <h3>bool IncomingDataQueue::checkSSRCInIncomingRTPPkt (<b>SyncSourceLink</b> &amp; sourceLink, bool is_new, InetAddress &amp; na, tpport_t tp) [protected]</h3>
<p>Apply collision and loop detection and correction algorithm when receiving RTP data packets. Follows section 8.2 in draft-ietf-avt-rtp-new.</p>

<p><b>Parameters</b></p>
<p><i>sourceLink</i> link to the source object.
<br/>
<i>is_new</i> whether the source has been just recorded.
<br/>
<i>na</i> data packet network address.
<br/>
<i>tp</i> data packet source transport port.</p>
<p><b>Returns</b></p>
<p>whether the packet must not be discarded.</p> <h3><b>SyncSourcesIterator</b> IncomingDataQueue::end () [inline]</h3> <h3>virtual bool IncomingDataQueue::end2EndDelayed (<b>IncomingRTPPktLink</b> &amp; ) [inline], [protected], [virtual]</h3> <h3>const <b>AppDataUnit</b> * IncomingDataQueue::getData (uint32 stamp, const <b>SyncSource</b> * src = NULL)</h3>
<p>Retreive data from a specific timestamped packet if such a packet is currently available in the receive buffer.</p>
<p><b>Parameters</b></p>
<p><i>stamp</i> Data unit timestamp.
<br/>
<i>src</i> Optional synchronization source selector.</p>
<p><b>Returns</b></p>
<p>data retrieved from the reception buffer.</p>
<p><b>Return values</b></p>
<p><i>null</i> pointer if no packet with such timestamp is available.</p>
<p><b>Examples</b> <br/> <b>audiorx.cpp</b>, <b>rtpduphello.cpp</b>, <b>rtphello.cpp</b>, and <b>rtplisten.cpp</b>.</p> <h3>uint16 IncomingDataQueue::getDefaultMaxPacketDropout () const [inline]</h3> <h3>uint16 IncomingDataQueue::getDefaultMaxPacketMisorder () const [inline]</h3> <h3>size_t IncomingDataQueue::getDefaultMembersSize () [inline], [static]</h3> <h3>uint8 IncomingDataQueue::getDefaultMinValidPacketSequence () const [inline]</h3> <h3>uint32 IncomingDataQueue::getFirstTimestamp (const <b>SyncSource</b> * src = NULL) const</h3>
<p>Get timestamp of first packet waiting in the queue.</p>
<p><b>Parameters</b></p>
<p><i>src</i> optional source selector.</p>
<p><b>Returns</b></p>
<p>timestamp of first arrival packet.</p>
<p><b>Examples</b> <br/> <b>audiorx.cpp</b>, <b>rtpduphello.cpp</b>, <b>rtphello.cpp</b>, and <b>rtplisten.cpp</b>.</p> <h3><b>CryptoContext</b> * IncomingDataQueue::getInQueueCryptoContext (uint32 ssrc)</h3>
<p>Get an input queue <b>CryptoContext</b> identified by SSRC.</p>
<p><b>Parameters</b></p>
<p><i>ssrc</i> Request <b>CryptoContext</b> for this incoming SSRC</p>
<p><b>Returns</b></p>
<p>Pointer to <b>CryptoContext</b> of the SSRC of NULL if no context available for this SSRC.</p> <h3>uint16 IncomingDataQueue::getMaxPacketDropout () const [inline]</h3> <h3>uint16 IncomingDataQueue::getMaxPacketMisorder () const [inline]</h3> <h3>uint8 IncomingDataQueue::getMinValidPacketSequence () const [inline]</h3>
<p>Get the minimun number of consecutive packets that must be received from a source before accepting its data packets.</p> <h3>virtual size_t IncomingDataQueue::getNextDataPacketSize () const [protected], [pure virtual]</h3>
<p>Implemented in <b>RTPDuplex</b>, <b>TRTPSessionBase&lt; RTPDataChannel, RTCPChannel, ServiceQueue &gt;</b>, and <b>TRTPSessionBase&lt; DualRTPUDPIPv4Channel, DualRTPUDPIPv4Channel, AVPQueue &gt;</b>.</p> <h3><b>IncomingDataQueue::IncomingRTPPktLink</b> * IncomingDataQueue::getWaiting (uint32 timestamp, const <b>SyncSource</b> * src = NULL) [protected]</h3>
<p>This is used to fetch a packet in the receive queue and to expire packets older than the current timestamp.</p>
<p><b>Returns</b></p>
<p>packet buffer object for current timestamp if found.</p>
<p><b>Parameters</b></p>
<p><i>timestamp</i> timestamp requested.
<br/>
<i>src</i> optional source selector</p>
<p><b>Note</b></p>
<p>if found, the packet is removed from the reception queue</p> <h3>bool IncomingDataQueue::insertRecvPacket (<b>IncomingRTPPktLink</b> * packetLink) [protected]</h3>
<p>Insert a just received packet in the queue (both general and source specific queues). If the packet was already in the queue (same SSRC and sequence number), it is not inserted but deleted.</p>

<p><b>Parameters</b></p>
<p><i>packetLink</i> link to a packet just received and generally validated and processed by onRTPPacketRecv.</p>
<p><b>Returns</b></p>
<p>whether the packet was successfully inserted.</p>
<p><b>Return values</b></p>
<p><i>false</i> when the packet is duplicated (there is already a packet from the same source with the same timestamp).
<br/>
<i>true</i> when the packet is not duplicated.</p> <h3>bool IncomingDataQueue::isWaiting (const <b>SyncSource</b> * src = NULL) const</h3>
<p>Determine if packets are waiting in the reception queue.</p>
<p><b>Parameters</b></p>
<p><i>src</i> Optional synchronization source selector.</p>
<p><b>Returns</b></p>
<p>True if packets are waiting.</p> <h3>virtual void IncomingDataQueue::onExpireRecv (<b>IncomingRTPPkt</b> &amp; ) [inline], [protected], [virtual]</h3>
<p>A hook to filter packets in the receive queue that are being expired. This hook may be used to do some application specific processing on expired packets before they are deleted.</p>

<p><b>Parameters</b></p>
<p><i>-</i> packet expired from the recv queue.</p> <h3>virtual void IncomingDataQueue::onNewSyncSource (const <b>SyncSource</b> &amp; ) [inline], [protected], [virtual]</h3>
<p>Virtual called when a new synchronization source has joined the session.</p>
<p><b>Parameters</b></p>
<p><i>-</i> new synchronization source</p>
<p><b>Examples</b> <br/> <b>rtplisten.cpp</b>.</p> <h3>virtual bool IncomingDataQueue::onRTPPacketRecv (<b>IncomingRTPPkt</b> &amp; ) [inline], [protected], [virtual]</h3>
<p>A virtual function to support parsing of arriving packets to determine if they should be kept in the queue and to dispatch events. A generic header validity check (as specified in RFC 1889) is performed on every incoming packet. If the generic check completes successfully, this method is called before the packet is actually inserted into the reception queue.</p>

<p>May be used to perform additional validity checks or to do some application specific processing.</p>

<p><b>Parameters</b></p>
<p><i>-</i> packet just received.</p>
<p><b>Returns</b></p>
<p>true if packet is kept in the incoming packets queue.</p> <h3>virtual bool IncomingDataQueue::onSRTPPacketError (<b>IncomingRTPPkt</b> &amp; pkt, int32 errorCode) [inline], [protected], [virtual]</h3>
<p>A hook that gets called if the decoding of an incoming SRTP was erroneous.</p>
<p><b>Parameters</b></p>
<p><i>pkt</i> The SRTP packet with error.
<br/>
<i>errorCode</i> The error code: -1 - SRTP authentication failure, -2 - replay check failed</p>
<p><b>Returns</b></p>
<p>True: put the packet in incoming queue for further processing by the applications; false: dismiss packet. The default implementation returns false.</p> <h3>void IncomingDataQueue::purgeIncomingQueue () [protected]</h3> <h3>void IncomingDataQueue::recordExtraction (const <b>IncomingRTPPkt</b> &amp; pkt) [protected]</h3>
<p>Log extraction of a packet from this source from the scheduled reception queue.</p>
<p><b>Parameters</b></p>
<p><i>pkt</i> Packet extracted from the queue.</p> <h3>bool IncomingDataQueue::recordReception (<b>SyncSourceLink</b> &amp; srcLink, const <b>IncomingRTPPkt</b> &amp; pkt, const timeval recvtime) [protected]</h3>
<p>Log reception of a new RTP packet from this source. Usually updates data such as the packet counter, the expected sequence number for the next packet and the time the last packet was received at.</p>

<p><b>Parameters</b></p>
<p><i>srcLink</i> Link structure for the synchronization source of this packet.
<br/>
<i>pkt</i> Packet just created and to be logged.
<br/>
<i>recvtime</i> Reception time.</p>
<p><b>Returns</b></p>
<p>whether, according to the source state and statistics, the packet is considered valid and must be inserted in the incoming packets queue.</p> <h3>virtual size_t IncomingDataQueue::recvData (unsigned char * buffer, size_t length, InetHostAddress &amp; host, tpport_t &amp; port) [protected], [pure virtual]</h3>
<p>This function performs the physical I/O for reading a packet from the source. It is a virtual that is overridden in the derived class.</p>

<p><b>Returns</b></p>
<p>number of bytes read.</p>
<p><b>Parameters</b></p>
<p><i>buffer</i> of read packet.
<br/>
<i>length</i> of data to read.
<br/>
<i>host</i> address of source.
<br/>
<i>port</i> number of source.</p>
<p>Implemented in <b>RTPDuplex</b>, <b>TRTPSessionBase&lt; RTPDataChannel, RTCPChannel, ServiceQueue &gt;</b>, and <b>TRTPSessionBase&lt; DualRTPUDPIPv4Channel, DualRTPUDPIPv4Channel, AVPQueue &gt;</b>.</p> <h3>void IncomingDataQueue::removeInQueueCryptoContext (<b>CryptoContext</b> * cc)</h3>
<p>Remove input queue <b>CryptoContext</b>. The endQueue method (provided by RTPQueue) also deletes all registered CryptoContexts.</p>

<p><b>Parameters</b></p>
<p><i>cc</i> Pointer to initialized <b>CryptoContext</b> to remove. If pointer if NULL then delete the whole queue</p> <h3>void IncomingDataQueue::renewLocalSSRC () [protected], [virtual]</h3>
<p>Reimplemented from <b>RTPQueueBase</b>.</p>
<p>Reimplemented in <b>RTPDataQueue</b>.</p> <h3>void IncomingDataQueue::setInQueueCryptoContext (<b>CryptoContext</b> * cc)</h3>
<p>Set input queue <b>CryptoContext</b>. The endQueue method (provided by RTPQueue) deletes all registered CryptoContexts.</p>

<p><b>Parameters</b></p>
<p><i>cc</i> Pointer to initialized <b>CryptoContext</b>.</p> <h3>void IncomingDataQueue::setMaxPacketDropout (uint16 packets) [inline]</h3>
<p>It also prevents packets sent after a restart of the source being immediately accepted.</p> <h3>void IncomingDataQueue::setMaxPacketMisorder (uint16 packets) [inline]</h3> <h3>void IncomingDataQueue::setMinValidPacketSequence (uint8 packets) [inline]</h3>
<p>When receiving packets from a new source, it may be convenient to reject a first few packets before we are really sure the source is valid. This method sets how many data packets must be received in sequence before the source is considered valid and the stack starts to accept its packets.</p>

<p><b>Note</b></p>
<p>the default (see <b>defaultMinValidPacketSequence()</b>) value for this parameter is 0, so that no packets are rejected (data packets are accepted from the first one).</p>
<p>this validation is performed after the generic header validation and the additional validation done in <b>onRTPPacketRecv()</b>.</p>

<p>if any valid RTCP packet is received from this source, it will be immediatly considered valid regardless of the number of sequential data packets received.</p> <p><b>Parameters</b></p>
<p><i>packets</i> number of sequential packet required</p> <h3>void IncomingDataQueue::setSourceExpirationPeriod (uint8 intervals) [inline], [protected]</h3>
<p>Set the number of RTCP intervals that the stack will wait to change the state of a source from stateActive to stateInactive, or to delete the source after being in stateInactive. Note that this value should be uniform accross all participants and SHOULD be fixed for a particular profile.</p>

<p><b>Parameters</b></p>
<p><i>intervals</i> number of RTCP report intervals</p>
<p><b>Note</b></p>
<p>If RTCP is not being used, the RTCP interval is assumed to be the default: 5 seconds.</p>
<p>The default for this value is, as RECOMMENDED, 5.</p> <h3>virtual size_t IncomingDataQueue::takeInDataPacket () [protected], [virtual]</h3>
<p>This function is used by the service thread to process the next incoming packet and place it in the receive list.</p>
<p><b>Returns</b></p>
<p>number of payload bytes received. &lt;0 if error.</p>
<p>Reimplemented in <b>SingleThreadRTPSession&lt; RTPDataChannel, RTCPChannel, ServiceQueue &gt;</b>, and <b>SingleThreadRTPSession&lt; SymmetricRTPChannel, SymmetricRTPChannel &gt;</b>.</p> <h2>Member Data Documentation</h2> <h3>std::list&lt;<b>CryptoContext</b> *&gt; IncomingDataQueue::cryptoContexts [protected]</h3> <h3>Mutex IncomingDataQueue::cryptoMutex [mutable], [protected]</h3> <h3>const uint16 IncomingDataQueue::defaultMaxPacketDropout [static], [protected]</h3> <h3>const uint16 IncomingDataQueue::defaultMaxPacketMisorder [static], [protected]</h3> <h3>const size_t IncomingDataQueue::defaultMembersSize [static], [protected]</h3> <h3>const uint8 IncomingDataQueue::defaultMinValidPacketSequence [static], [protected]</h3> <h3>uint16 IncomingDataQueue::maxPacketDropout [protected]</h3> <h3>uint16 IncomingDataQueue::maxPacketMisorder [protected]</h3> <h3>uint8 IncomingDataQueue::minValidPacketSequence [protected]</h3> <h3><b>IncomingRTPPktLink</b>* IncomingDataQueue::recvFirst [protected]</h3> <h3><b>IncomingRTPPktLink</b> * IncomingDataQueue::recvLast [protected]</h3> <h3>ThreadLock IncomingDataQueue::recvLock [mutable], [protected]</h3> <h3>uint8 IncomingDataQueue::sourceExpirationPeriod [protected]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
