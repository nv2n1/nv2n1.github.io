---
title: "QueueRTCPManager(3)"
name: "queuertcpmanager"
section: "3"
letter: "q"
url: "/docs/linux/man/3-queuertcpmanager/"
description: "QueueRTCPManager – Adds generic management of RTCP functions to an RTP data queue."
---

<p>QueueRTCPManager – Adds generic management of RTCP functions to an RTP data queue.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cqueue.h&gt;</code></pre><p>Inherits RTPDataQueue, and RTCPCompoundHandler.</p><p>Inherited by AVPQueue.</p><h3>Public Member Functions</h3><p>RTCPSenderInfo * getMRSenderInfo (SyncSource &amp;src) Get the most recent sender report received from a synchronization source. RTCPReceiverInfo * getMRReceiverInfo (SyncSource &amp;srcFrom) Ask for the info in the most recent receiver report about the local source received from the source given as parameter. void setLeavingDelay (microtimeout_t delay) Set how much time the stack will wait before deleting a synchronization source that has sent an RTCP BYE packet. void setEnd2EndDelay (microtimeout_t t) This method sets the maximum end to end delay allowed. microtimeout_t getDefaultEnd2EndDelay () const microtimeout_t getEnd2EndDelay () const void setSendersControlFraction (float fraction) Specify the fraction of the total control bandwith to be dedicated to senders reports. void setMinRTCPInterval (microtimeout_t interval) Manually set the minimum interval for sending RTP compound packets. uint32 getSendRTCPPacketCount () const Get the total number of RTCP packets sent until now. void setOutQueueCryptoContextCtrl (CryptoContextCtrl *cc) Set output queue CryptoContext. void removeOutQueueCryptoContextCtrl (CryptoContextCtrl *cc) Remove output queue CryptoContext. CryptoContextCtrl * getOutQueueCryptoContextCtrl (uint32 ssrc) Get an output queue CryptoContext identified by SSRC. void setInQueueCryptoContextCtrl (CryptoContextCtrl *cc) Set input queue CryptoContext. void removeInQueueCryptoContextCtrl (CryptoContextCtrl *cc) Remove input queue CryptoContext. CryptoContextCtrl * getInQueueCryptoContextCtrl (uint32 ssrc) Get an input queue CryptoContext identified by SSRC.</p><p>Public Member Functions inherited from RTPDataQueue void setTypeOfService (Tos tos) Specify the kind of service the application expects to use. void enableStack () Enable packet queue processing in the stack. void disableStack () Disable packet queue processing in the stack. bool isActive () const Get active connection state flag. uint32 getCurrentTimestamp () const Get the timestamp that should be given for a packet whose payload sampling instant corresponds to the current system time. void setSessionBandwidth (uint32 bw) Specify the bandwidth of the current session. uint32 getDefaultSessionBandwidth () const uint32 getSessionBandwidth () const void setTimeclock () Set the packet timeclock for synchronizing timestamps. timeout_t getTimeclock () const Get the packet timeclock for synchronizing timestamps.</p><p>Public Member Functions inherited from IncomingDataQueue SyncSourcesIterator begin () SyncSourcesIterator end () const AppDataUnit * getData (uint32 stamp, const SyncSource *src=NULL) Retreive data from a specific timestamped packet if such a packet is currently available in the receive buffer. bool isWaiting (const SyncSource *src=NULL) const Determine if packets are waiting in the reception queue. uint32 getFirstTimestamp (const SyncSource *src=NULL) const Get timestamp of first packet waiting in the queue. void setMinValidPacketSequence (uint8 packets) When receiving packets from a new source, it may be convenient to reject a first few packets before we are really sure the source is valid. uint8 getDefaultMinValidPacketSequence () const uint8 getMinValidPacketSequence () const Get the minimun number of consecutive packets that must be received from a source before accepting its data packets. void setMaxPacketMisorder (uint16 packets) uint16 getDefaultMaxPacketMisorder () const uint16 getMaxPacketMisorder () const void setMaxPacketDropout (uint16 packets) It also prevents packets sent after a restart of the source being immediately accepted. uint16 getDefaultMaxPacketDropout () const uint16 getMaxPacketDropout () const void setInQueueCryptoContext (CryptoContext *cc) Set input queue CryptoContext. void removeInQueueCryptoContext (CryptoContext *cc) Remove input queue CryptoContext. CryptoContext * getInQueueCryptoContext (uint32 ssrc) Get an input queue CryptoContext identified by SSRC.</p><pre><code>Public Member Functions inherited from IncomingDataQueueBase
size_t getDefaultMaxRecvPacketSize () const
size_t getMaxRecvPacketSize () const
void setMaxRecvPacketSize (size_t maxsize)</code></pre><p>Public Member Functions inherited from RTPQueueBase bool setPayloadFormat (const PayloadFormat &amp;pf) Set the payload format in use, for timing and payload type identification purposes. uint32 getLocalSSRC () const uint32 getCurrentRTPClockRate () const Get the clock rate in RTP clock units (for instance, 8000 units per second for PCMU, or 90000 units per second for MP2T). PayloadType getCurrentPayloadType () const timeval getInitialTime () const</p><p>Public Member Functions inherited from OutgoingDataQueue bool addDestination (const InetHostAddress &amp;ia, tpport_t dataPort=DefaultRTPDataPort, tpport_t controlPort=0) bool addDestination (const InetMcastAddress &amp;ia, tpport_t dataPort=DefaultRTPDataPort, tpport_t controlPort=0) bool forgetDestination (const InetHostAddress &amp;ia, tpport_t dataPort=DefaultRTPDataPort, tpport_t controlPort=0) bool forgetDestination (const InetMcastAddress &amp;ia, tpport_t dataPort=DefaultRTPDataPort, tpport_t controlPort=0) void addContributor (uint32 csrc) Add csrc as the CSRC identifier of a new contributor. bool removeContributor (uint32 csrc) Remove CSRC from the list of contributors. bool isSending () const Determine if outgoing packets are waiting to send. void putData (uint32 stamp, const unsigned char *data=NULL, size_t len=0) This is used to create a data packet in the send queue. void sendImmediate (uint32 stamp, const unsigned char *data=NULL, size_t len=0) This is used to create a data packet and send it immediately. void setPadding (uint8 paddinglen) Set padding. void setMark (bool mark) Set marker bit for the packet in which the next data provided will be send. bool getMark () const Get whether the mark bit will be set in the next packet. size_t setPartial (uint32 timestamp, unsigned char *data, size_t offset, size_t max) Set partial data for an already queued packet. microtimeout_t getDefaultSchedulingTimeout () const void setSchedulingTimeout (microtimeout_t to) Set the default scheduling timeout to use when no data packets are waiting to be sent. microtimeout_t getDefaultExpireTimeout () const void setExpireTimeout (microtimeout_t to) Set the expired"timerforexpiringpacketspendinginthesendqueuewhichhavegoneunsentandarealreadytoo latetobesentnow. microtimeout_t getExpireTimeout () const uint32 getSendPacketCount () const Get the total number of packets sent so far. uint32 getSendOctetCount () const Get the total number of octets (payload only) sent so far. uint16 getSequenceNumber () const Get the sequence number of the next outgoing packet. void setOutQueueCryptoContext (CryptoContext *cc) Set output queue CryptoContext. void removeOutQueueCryptoContext (CryptoContext *cc) Remove output queue CryptoContext. CryptoContext * getOutQueueCryptoContext (uint32 ssrc) Get an output queue CryptoContext identified by SSRC.</p><pre><code>Public Member Functions inherited from OutgoingDataQueueBase
size_t getDefaultMaxSendSegmentSize ()
void setMaxSendSegmentSize (size_t size)
Set maximum payload segment size before fragmenting sends. size_t getMaxSendSegmentSize ()</code></pre><h3>Protected Member Functions</h3><pre><code>QueueRTCPManager (uint32 size=RTPDataQueue::defaultMembersHashSize, RTPApplication &amp;app=defaultApplication())
QueueRTCPManager (uint32 ssrc, uint32 size=RTPDataQueue::defaultMembersHashSize, RTPApplication &amp;app=defaultApplication())
virtual ~QueueRTCPManager ()
const RTPApplication &amp; getApplication ()
void setControlBandwidth (float fraction)
float getControlBandwidth () const
void controlTransmissionService ()
Build and send RTCP packets following timing rules (including the timerreconsideration"algorithm). void controlReceptionService ()
Process incoming RTCP packets pending in the control reception socket. bool checkSSRCInRTCPPkt (SyncSourceLink &amp;sourceLink, bool is_new, InetAddress &amp;na, tpport_t tp)
Appy collision and loop detection and correction algorithm when receiving RTCP packets. void endQueueRTCPManager ()
virtual void onGotSR (SyncSource &amp;source, SendReport &amp;SR, uint8 blocks)
Plug-in for processing (acquire information carried in) an incoming RTCP Sender Report. virtual void onGotRR (SyncSource &amp;source, RecvReport &amp;RR, uint8 blocks)
Plug-in for processing (acquire information carried in) an incoming RTCP Receiver Report. bool onGotSDES (SyncSource &amp;source, RTCPPacket &amp;pkt)
virtual bool onGotSDESChunk (SyncSource &amp;source, SDESChunk &amp;chunk, size_t len)
Plug-in for handling of SDES chunks. virtual void onGotAPP (SyncSource &amp;, RTCPCompoundHandler::APPPacket &amp;, size_t)
Plug-in for handling of APP (application specific) RTCP packets. timeval getRTCPCheckInterval ()
uint32 getLastSendPacketCount () const
Get the number of data packets sent at the time the last SR was generated. void setPrevMembersNum (uint32 n)
uint32 getPrevMembersCount () const
size_t dispatchBYE (const std::string &amp;reason)
This method is used to send an RTCP BYE packet. size_t sendControlToDestinations (unsigned char *buffer, size_t len)</code></pre><p>Protected Member Functions inherited from RTPDataQueue RTPDataQueue (uint32 size=defaultMembersHashSize) Constructor. RTPDataQueue (uint32 *ssrc, uint32 size=defaultMembersHashSize) Using this constructor you can start a session with the given ssrc, instead of the usual randomly generated one. virtual ~RTPDataQueue () The queue destructor flushes the queue and stops all services. virtual void timerTick () A plugin point for timer tick driven events. void renewLocalSSRC () void endQueue () This method ends the queue. virtual bool isPendingData (microtimeout_t timeout)=0 This function is used to check for and schedule against arriving packets based on the derived connection type.</p><p>Protected Member Functions inherited from IncomingDataQueue IncomingDataQueue (uint32 size) virtual ~IncomingDataQueue () bool checkSSRCInIncomingRTPPkt (SyncSourceLink &amp;sourceLink, bool is_new, InetAddress &amp;na, tpport_t tp) Apply collision and loop detection and correction algorithm when receiving RTP data packets. void setSourceExpirationPeriod (uint8 intervals) Set the number of RTCP intervals that the stack will wait to change the state of a source from stateActive to stateInactive, or to delete the source after being in stateInactive. virtual size_t takeInDataPacket () This function is used by the service thread to process the next incoming packet and place it in the receive list. IncomingDataQueue::IncomingRTPPktLink * getWaiting (uint32 timestamp, const SyncSource *src=NULL) This is used to fetch a packet in the receive queue and to expire packets older than the current timestamp. bool recordReception (SyncSourceLink &amp;srcLink, const IncomingRTPPkt &amp;pkt, const timeval recvtime) Log reception of a new RTP packet from this source. void recordExtraction (const IncomingRTPPkt &amp;pkt) Log extraction of a packet from this source from the scheduled reception queue. void purgeIncomingQueue () virtual void onNewSyncSource (const SyncSource &amp;) Virtual called when a new synchronization source has joined the session. virtual bool onRTPPacketRecv (IncomingRTPPkt &amp;) A virtual function to support parsing of arriving packets to determine if they should be kept in the queue and to dispatch events. virtual void onExpireRecv (IncomingRTPPkt &amp;) A hook to filter packets in the receive queue that are being expired. virtual bool onSRTPPacketError (IncomingRTPPkt &amp;pkt, int32 errorCode) A hook that gets called if the decoding of an incoming SRTP was erroneous. bool insertRecvPacket (IncomingRTPPktLink *packetLink) Insert a just received packet in the queue (both general and source specific queues). virtual size_t recvData (unsigned char *buffer, size_t length, InetHostAddress &amp;host, tpport_t &amp;port)=0 This function performs the physical I/O for reading a packet from the source. virtual size_t getNextDataPacketSize () const =0</p><pre><code>Protected Member Functions inherited from IncomingDataQueueBase
IncomingDataQueueBase ()
virtual ~IncomingDataQueueBase ()
Protected Member Functions inherited from RTPQueueBase
RTPQueueBase (uint32 *ssrc=NULL)
void setLocalSSRC (uint32 ssrc)
uint32 getLocalSSRCNetwork () const
virtual ~RTPQueueBase ()
Protected Member Functions inherited from MembershipBookkeeping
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
void addConflict (const InetAddress &amp;na, tpport_t dtp, tpport_t ctp)
Protected Member Functions inherited from OutgoingDataQueue
OutgoingDataQueue ()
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
virtual ~OutgoingDataQueueBase ()</code></pre><p>Protected Member Functions inherited from DestinationListHandler void writeLockDestinationList () const bool addDestinationToList (const InetAddress &amp;ia, tpport_t data, tpport_t control) Locks the object before modifying it. bool removeDestinationFromList (const InetAddress &amp;ia, tpport_t dataPort, tpport_t controlPort) Locks the object before modifying it. DestinationListHandler () ~DestinationListHandler () bool isSingleDestination () const Get whether there is only a destination in the list. TransportAddress * getFirstDestination () const void lockDestinationList () const void unlockDestinationList () const</p><pre><code>Protected Member Functions inherited from RTCPCompoundHandler
RTCPCompoundHandler (uint16 mtu=defaultPathMTU)
~RTCPCompoundHandler ()
bool checkCompoundRTCPHeader (size_t len)
Perform RTCP compound packet header validity check as specified in draft-ietv-avt-rtp-new.
void setPathMTU (uint16 mtu)
uint16 getPathMTU ()</code></pre><h3>Additional Inherited Members</h3><p>Public Types inherited from RTPDataQueue enum Tos { tosBestEffort, tosEnhanced } rtp.h cc++/rtp.h</p><pre><code>Static Public Member Functions inherited from IncomingDataQueue
static size_t getDefaultMembersSize ()</code></pre><p>Protected Types inherited from RTCPCompoundHandler enum { defaultPathMTU = 1500 }</p><p>Protected Attributes inherited from IncomingDataQueue ThreadLock recvLock IncomingRTPPktLink * recvFirst IncomingRTPPktLink * recvLast uint8 minValidPacketSequence uint16 maxPacketMisorder uint16 maxPacketDropout uint8 sourceExpirationPeriod Mutex cryptoMutex std::list&lt; CryptoContext * &gt; cryptoContexts</p><p>Protected Attributes inherited from ConflictHandler ConflictingTransportAddress * firstConflict ConflictingTransportAddress * lastConflict</p><p>Protected Attributes inherited from OutgoingDataQueue Mutex cryptoMutex std::list&lt; CryptoContext * &gt; cryptoContexts</p><p>Protected Attributes inherited from DestinationListHandler std::list&lt; TransportAddress * &gt; destList</p><p>Protected Attributes inherited from RTCPCompoundHandler unsigned char * rtcpSendBuffer unsigned char * rtcpRecvBuffer</p><p>Static Protected Attributes inherited from IncomingDataQueue static const uint8 defaultMinValidPacketSequence static const uint16 defaultMaxPacketMisorder static const uint16 defaultMaxPacketDropout static const size_t defaultMembersSize</p><p>Static Protected Attributes inherited from MembershipBookkeeping static const size_t defaultMembersHashSize static const uint32 SEQNUMMOD</p><h2>Detailed Description</h2>
<p>Adds generic management of RTCP functions to an RTP data queue.</p>
<p>Extends an RTP data i/o queue adding management of RTCP functions:</p>

<p>Provide feedback on the quality of the data distribution.</p>

<p>Convey the CNAME (persistent transport-level identifier) for every RTP source.</p>

<p>Control the sending rate of RTCP packets</p>

<p>Convey minimal control information about the participants</p>

<p>This class implements generic RTCP behaviour (as specified in RFC 1889/draft-ietf-avt-rtp-new) and may be specialized for specific profiles (see <b>AVPQueue</b>) or particular RTCP extensions.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>QueueRTCPManager::QueueRTCPManager (uint32 size = <b>RTPDataQueue::defaultMembersHashSize</b><b>, </b><b>RTPApplication</b><b> &amp; app = </b><b>defaultApplication</b>()<b>)</b> [protected]<b></b></h3> <h3>QueueRTCPManager::QueueRTCPManager (uint32 ssrc, uint32 size = <b>RTPDataQueue::defaultMembersHashSize</b><b>, </b><b>RTPApplication</b><b> &amp; app = </b><b>defaultApplication</b>()<b>)</b> [protected]<b></b></h3> <h3>virtual QueueRTCPManager::~QueueRTCPManager () [protected], [virtual]</h3> <h2>Member Function Documentation</h2> <h3>bool QueueRTCPManager::checkSSRCInRTCPPkt (<b>SyncSourceLink</b> &amp; sourceLink, bool is_new, InetAddress &amp; na, tpport_t tp) [protected]</h3>
<p>Appy collision and loop detection and correction algorithm when receiving RTCP packets. Follows section 8.2 in draft-ietf-avp-rtp-new.</p>

<p><b>Parameters</b></p>
<p><i>sourceLink</i> link to the source object.
<br/>
<i>is_new</i> whether the source has been just recorded.
<br/>
<i>na</i> RTCP packet network address.
<br/>
<i>tp</i> RTCP packet source transport port.</p>
<p><b>Returns</b></p>
<p>whether the packet must not be discarded.</p> <h3>void QueueRTCPManager::controlReceptionService () [protected]</h3>
<p>Process incoming RTCP packets pending in the control reception socket.</p> <h3>void QueueRTCPManager::controlTransmissionService () [protected]</h3>
<p>Build and send RTCP packets following timing rules (including the &quot;timer reconsideration&quot; algorithm).</p> <h3>size_t QueueRTCPManager::dispatchBYE (const std::string &amp; reason) [protected], [virtual]</h3>
<p>This method is used to send an RTCP BYE packet. An RTCP BYE packet is sent when one of the the following circumstances occur:</p>
<ul> <li>when leaving the session</li> <li>when we have detected that another synchronization source in the same session is using the same SSRC identifier as us.</li>
</ul>
<p>Try to post a BYE message. It will send a BYE packet as long as at least one RTP or RTCP packet has been sent before. If the number of members in the session is more than 50, the algorithm described in section 6.3.7 of RFC 3550 is applied in order to avoid a flood of BYE messages.</p>

<p><b>Parameters</b></p>
<p><i>reason</i> reason to specify in the BYE packet.</p>
<p>Reimplemented from <b>RTPQueueBase</b>.</p>
<p>Reimplemented in <b>SingleThreadRTPSession&lt; RTPDataChannel, RTCPChannel, ServiceQueue &gt;</b>, <b>SingleThreadRTPSession&lt; SymmetricRTPChannel, SymmetricRTPChannel &gt;</b>, <b>TRTPSessionBase&lt; RTPDataChannel, RTCPChannel, ServiceQueue &gt;</b>, and <b>TRTPSessionBase&lt; DualRTPUDPIPv4Channel, DualRTPUDPIPv4Channel, AVPQueue &gt;</b>.</p> <h3>void QueueRTCPManager::endQueueRTCPManager () [protected]</h3> <h3>const <b>RTPApplication</b> &amp; QueueRTCPManager::getApplication () [inline], [protected]</h3> <h3>float QueueRTCPManager::getControlBandwidth () const [inline], [protected]</h3> <h3><b>microtimeout_t</b> QueueRTCPManager::getDefaultEnd2EndDelay () const [inline]</h3> <h3><b>microtimeout_t</b> QueueRTCPManager::getEnd2EndDelay () const [inline]</h3> <h3><b>CryptoContextCtrl</b> * QueueRTCPManager::getInQueueCryptoContextCtrl (uint32 ssrc)</h3>
<p>Get an input queue <b>CryptoContext</b> identified by SSRC.</p>
<p><b>Parameters</b></p>
<p><i>ssrc</i> Request <b>CryptoContext</b> for this incoming SSRC</p>
<p><b>Returns</b></p>
<p>Pointer to <b>CryptoContext</b> of the SSRC of NULL if no context available for this SSRC.</p> <h3>uint32 QueueRTCPManager::getLastSendPacketCount () const [inline], [protected]</h3>
<p>Get the number of data packets sent at the time the last SR was generated.</p> <h3><b>RTCPReceiverInfo</b> * QueueRTCPManager::getMRReceiverInfo (<b>SyncSource</b> &amp; srcFrom)</h3>
<p>Ask for the info in the most recent receiver report about the local source received from the source given as parameter.</p>
<p><b>Parameters</b></p>
<p><i>srcFrom</i> Source of the receiver info.</p>
<p><b>Returns</b></p>
<p>most recent receiver info received from src.</p>
<p><b>Return values</b></p>
<p><i>NULL</i> when no receiver report has been received from the specified source.</p> <h3><b>RTCPSenderInfo</b> * QueueRTCPManager::getMRSenderInfo (<b>SyncSource</b> &amp; src)</h3>
<p>Get the most recent sender report received from a synchronization source.</p>
<p><b>Parameters</b></p>
<p><i>src</i> Synchronization source of the sender info.</p>
<p><b>Returns</b></p>
<p>Most recent sender info received from src.</p>
<p><b>Return values</b></p>
<p><i>NULL</i> when no sender report has been received from the specified source.</p> <h3><b>CryptoContextCtrl</b> * QueueRTCPManager::getOutQueueCryptoContextCtrl (uint32 ssrc)</h3>
<p>Get an output queue <b>CryptoContext</b> identified by SSRC.</p>
<p><b>Parameters</b></p>
<p><i>ssrc</i> Request <b>CryptoContext</b> for this incoming SSRC</p>
<p><b>Returns</b></p>
<p>Pointer to <b>CryptoContext</b> of the SSRC of NULL if no context available for this SSRC.</p> <h3>uint32 QueueRTCPManager::getPrevMembersCount () const [inline], [protected]</h3> <h3>timeval QueueRTCPManager::getRTCPCheckInterval (void ) [inline], [protected]</h3> <h3>uint32 QueueRTCPManager::getSendRTCPPacketCount () const [inline]</h3>
<p>Get the total number of RTCP packets sent until now.</p> <h3>virtual void QueueRTCPManager::onGotAPP (<b>SyncSource</b> &amp; , <b>RTCPCompoundHandler::APPPacket</b> &amp; , size_t ) [inline], [protected], [virtual]</h3>
<p>Plug-in for handling of APP (application specific) RTCP packets.</p>
<p><b>Parameters</b></p>
<p><i>-</i> Synchronization source of this packet.
<br/>
<i>-</i> RTCP APP packet struct.
<br/>
<i>-</i> Length of the app data packet, including ssrc. name and app. specific data.</p> <h3>virtual void QueueRTCPManager::onGotRR (<b>SyncSource</b> &amp; source, <b>RecvReport</b> &amp; RR, uint8 blocks) [protected], [virtual]</h3>
<p>Plug-in for processing (acquire information carried in) an incoming RTCP Receiver Report. The default implementation in this class only processes the receiver report blocks about the local source.</p>

<p><b>Parameters</b></p>
<p><i>source</i> Synchronization source this report comes from.
<br/>
<i>RR</i> Receiver report structure
<br/>
<i>blocks</i> Number of report blocks in the packet</p>
<p><b>Examples</b> <br/> <b>rtplisten.cpp</b>.</p> <h3>bool QueueRTCPManager::onGotSDES (<b>SyncSource</b> &amp; source, <b>RTCPPacket</b> &amp; pkt) [protected]</h3>
<p><b>Parameters</b></p>
<p><i>source</i> Synchronization source of SDES RTCP packet.
<br/>
<i>pkt</i> SDES RTCP packet received.</p> <h3>virtual bool QueueRTCPManager::onGotSDESChunk (<b>SyncSource</b> &amp; source, <b>SDESChunk</b> &amp; chunk, size_t len) [protected], [virtual]</h3>
<p>Plug-in for handling of SDES chunks.</p>
<p><b>Parameters</b></p>
<p><i>source</i> Synchronization source of SDES chunk.
<br/>
<i>chunk</i> SDES chunk structure.
<br/>
<i>len</i> Length of chunk, in octets.</p>
<p><b>Returns</b></p>
<p>whether there was a CNAME.</p>
<p><b>Examples</b> <br/> <b>rtplisten.cpp</b>.</p> <h3>virtual void QueueRTCPManager::onGotSR (<b>SyncSource</b> &amp; source, <b>SendReport</b> &amp; SR, uint8 blocks) [protected], [virtual]</h3>
<p>Plug-in for processing (acquire information carried in) an incoming RTCP Sender Report. The default implementation in this class only processes the sender information and the receiver report blocks about the local source.</p>

<p><b>Parameters</b></p>
<p><i>source</i> Synchronization source this report comes from.
<br/>
<i>SR</i> Sender report structure.
<br/>
<i>blocks</i> Number of report blocks in the packet.</p>
<p><b>Examples</b> <br/> <b>rtplisten.cpp</b>.</p> <h3>void QueueRTCPManager::removeInQueueCryptoContextCtrl (<b>CryptoContextCtrl</b> * cc)</h3>
<p>Remove input queue <b>CryptoContext</b>. The endQueue method (provided by RTPQueue) also deletes all registered CryptoContexts.</p>

<p><b>Parameters</b></p>
<p><i>cc</i> Pointer to initialized <b>CryptoContext</b> to remove. If pointer if NULL then delete the whole queue</p> <h3>void QueueRTCPManager::removeOutQueueCryptoContextCtrl (<b>CryptoContextCtrl</b> * cc)</h3>
<p>Remove output queue <b>CryptoContext</b>. The endQueue method (provided by RTPQueue) also deletes all registered CryptoContexts.</p>

<p><b>Parameters</b></p>
<p><i>cc</i> Pointer to initialized <b>CryptoContext</b> to remove.</p> <h3>size_t QueueRTCPManager::sendControlToDestinations (unsigned char * buffer, size_t len) [protected]</h3> <h3>void QueueRTCPManager::setControlBandwidth (float fraction) [inline], [protected]</h3> <h3>void QueueRTCPManager::setEnd2EndDelay (<b>microtimeout_t</b> t) [inline]</h3>
<p>This method sets the maximum end to end delay allowed. If the processing delay plus the trip time for a packet is greater than the end to end delay, the packet is discarded, and the application cannot get it.</p>

<p>This is a way of setting an upper bound to the end to end delay, computed as the elapsed time between the packet timestamping at the sender side, and the picking of the packet at the receiver side.</p>

<p><b>Parameters</b></p>
<p><i>t</i> maximum end to end delay allowed. A value of 0 implies there is no limit and is the default</p> <h3>void QueueRTCPManager::setInQueueCryptoContextCtrl (<b>CryptoContextCtrl</b> * cc)</h3>
<p>Set input queue <b>CryptoContext</b>. The endQueue method (provided by RTPQueue) deletes all registered CryptoContexts.</p>

<p><b>Parameters</b></p>
<p><i>cc</i> Pointer to initialized <b>CryptoContext</b>.</p> <h3>void QueueRTCPManager::setLeavingDelay (<b>microtimeout_t</b> delay) [inline]</h3>
<p>Set how much time the stack will wait before deleting a synchronization source that has sent an RTCP BYE packet.</p>
<p><b>Parameters</b></p>
<p><i>delay</i> delay in microseconds.</p>
<p><b>Note</b></p>
<p>The default delay is 1000000 microseconds</p> <h3>void QueueRTCPManager::setMinRTCPInterval (<b>microtimeout_t</b> interval) [inline]</h3>
<p>Manually set the minimum interval for sending RTP compound packets.</p>
<p><b>Parameters</b></p>
<p><i>interval</i> minimum interval between RTCP packets, in microseconds.</p>
<p><b>See also</b></p>
<p>computeRTCPInterval()</p> <h3>void QueueRTCPManager::setOutQueueCryptoContextCtrl (<b>CryptoContextCtrl</b> * cc)</h3>
<p>Set output queue <b>CryptoContext</b>. The endQueue method (provided by RTPQueue) deletes all registered CryptoContexts.</p>

<p><b>Parameters</b></p>
<p><i>cc</i> Pointer to initialized <b>CryptoContext</b>.</p> <h3>void QueueRTCPManager::setPrevMembersNum (uint32 n) [inline], [protected]</h3>
<p><b>Parameters</b></p>
<p><i>n</i> Number of members.</p> <h3>void QueueRTCPManager::setSendersControlFraction (float fraction) [inline]</h3>
<p>Specify the fraction of the total control bandwith to be dedicated to senders reports.</p>
<p><b>Parameters</b></p>
<p><i>fraction</i> fraction of bandwidth, must be between 0 an 1.</p>
<p>This method sets the fraction of the global control bandwidth that will be dedicated to senders reports. Of course, 1 - fraction will be dedicated to receivers reports.</p>

<p><b>See also</b></p>
<p><b>setControlBandwidth</b></p> <h2>Member Data Documentation</h2> <h3>uint32 QueueRTCPManager::rtcpPMembers</h3> <h3>timeval QueueRTCPManager::rtcpTc</h3> <h3>timeval QueueRTCPManager::rtcpTn</h3> <h3>timeval QueueRTCPManager::rtcpTp</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
