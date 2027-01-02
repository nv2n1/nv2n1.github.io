---
title: "RTPPacket(3)"
name: "rtppacket"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtppacket/"
description: "RTPPacket – A base class for both IncomingRTPPkt and OutgoingRTPPkt."
---

<p>RTPPacket – A base class for both <b>IncomingRTPPkt</b> and <b>OutgoingRTPPkt</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rtppkt.h&gt;</code></pre><p>Inherited by IncomingRTPPkt, and OutgoingRTPPkt.</p><h3>Classes</h3><p>struct RFC2833Payload a structure defining RFC2833 Telephony events.</p><h3>Public Member Functions</h3><p>RTPPacket (const unsigned char *const block, size_t len, bool duplicate=false) Constructor, construct a packet object given the memory zone its content (header and payload) is stored. RTPPacket (size_t hdrlen, size_t plen, uint8 paddinglen, CryptoContext *pcc=NULL) Construct a packet object without specifying its real content yet. uint32 getHeaderSize () const Get the length of the header, including contributing sources identifiers and header extension, if present. const uint8 *const getPayload () const uint32 getPayloadSize () const PayloadType getPayloadType () const uint16 getSeqNum () const uint32 getTimestamp () const uint8 getProtocolVersion () const bool isPadded () const Ask whether the packet contains padding bytes at the end. uint8 getPaddingSize () const Get the number of octets padding the end of the payload section. bool isMarked () const Ask whether the packet is marked (for isntance, is a new talk spurt in some audio profiles). bool isExtended () const Ask whether the packet contains header extensions. uint16 getCSRCsCount () const Get the number of contributing sources specified in the packet header. const uint32 * getCSRCs () const Get the 32-bit identifiers of the contributing sources for the packet as an array, of length getCSRCsCount(). uint16 getHdrExtUndefined () const Get the first 16 bits (in network order) of the header of the RTP header extension. uint32 getHdrExtSize () const Get the length (in octets) of the data contained in the header extension. const unsigned char * getHdrExtContent () const Get the content of the header extension. const unsigned char *const getRawPacket () const Get the raw packet as it will be sent through the network. uint32 getRawPacketSize () const Get the raw packet length, including header, extension, payload and padding. uint32 getRawPacketSizeSrtp () const size_t getSizeOfFixedHeader () const void reComputePayLength (bool padding) Re-compute payload length. struct RFC2833Payload * getRaw2833Payload (void) Fetch a raw 2833 packet. uint16 get2833Duration (void) Fetch 2833 duration field. void set2833Duration (uint16 timestamp) Set 2833 duration field.</p><h3>Protected Member Functions</h3><pre><code>virtual ~RTPPacket ()
Destructor, free the buffer provided in the constructor. void endPacket ()
Free memory allocated for the packet. RTPFixedHeader * getHeader () const
Return low level structure for the header of the packet. void setExtension (bool e)
const RTPHeaderExt * getHeaderExt () const
Get a pointer to RTPHeaderExt pointing after the RTP header (fixed part plus contributing sources). uint32 getRawTimestamp () const
Obtain the absolute timestamp carried in the packet header. void setbuffer (const void *src, size_t len, size_t pos)</code></pre><h3>Protected Attributes</h3><p>uint16 cachedSeqNum Packet sequence number in host order. uint32 cachedTimestamp Packet timestamp in host order (includes initial shift). uint32 srtpDataOffset Offset into packet memory pointing to area for SRTP data. int32 srtpLength Lebgth of additional SRTP data. uint32 total total length, including header, payload and padding uint32 payloadSize note: payload (not full packet) size.</p><h2>Detailed Description</h2>
<p>A base class for both <b>IncomingRTPPkt</b> and <b>OutgoingRTPPkt</b>.</p>
<p>Provides common low level header structures and related methods. This class provides an interface that allows for partial and generic manipulation of RTP data packets. Values are returned in host order, except raw structures, which are returned as they are sent through the network.</p>

<p><b>Author</b></p>
<p>David Sugar dyfet@ostel.com</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>RTPPacket::RTPPacket (const unsigned char *const block, size_t len, bool duplicate = false)</h3>
<p>Constructor, construct a packet object given the memory zone its content (header and payload) is stored. Commonly used to build <b>RTPPacket</b> objects from incoming data.</p>

<p><b>Parameters</b></p>
<p><i>block</i> whole packet
<br/>
<i>len</i> total length (header + payload + padding) of the packet
<br/>
<i>duplicate</i> whether to memcopy the packet. At present, this feature is not used.</p>
<p><b>Note</b></p>
<p>used in <b>IncomingRTPPkt</b>.</p> <h3>RTPPacket::RTPPacket (size_t hdrlen, size_t plen, uint8 paddinglen, <b>CryptoContext</b> * pcc = NULL)</h3>
<p>Construct a packet object without specifying its real content yet. Commonly used for outgoing packets. Header fields and payload must be filled in by another methods or by a derived constructor.</p>

<p><b>Parameters</b></p>
<p><i>hdrlen</i> length of the header (including CSRC and extension).
<br/>
<i>plen</i> payload length.
<br/>
<i>paddinglen</i> pad packet to a multiple of paddinglen</p>
<p><b>Note</b></p>
<p>used in <b>OutgoingRTPPkt</b>.</p> <h3>virtual RTPPacket::~RTPPacket () [inline], [protected], [virtual]</h3>
<p>Destructor, free the buffer provided in the constructor.</p> <h2>Member Function Documentation</h2> <h3>void RTPPacket::endPacket () [protected]</h3>
<p>Free memory allocated for the packet.</p> <h3>uint16 RTPPacket::get2833Duration (void ) [inline]</h3>
<p>Fetch 2833 duration field.</p>
<p><b>Returns</b></p>
<p>2833 duration in native host machine byte order.</p> <h3>const uint32 * RTPPacket::getCSRCs () const [inline]</h3>
<p>Get the 32-bit identifiers of the contributing sources for the packet as an array, of length <b>getCSRCsCount()</b>.</p>
<p><b>Returns</b></p>
<p>An array of CSRC identifiers as they are in the packet (in network order).</p> <h3>uint16 RTPPacket::getCSRCsCount () const [inline]</h3>
<p>Get the number of contributing sources specified in the packet header.</p> <h3>const unsigned char * RTPPacket::getHdrExtContent () const [inline]</h3>
<p>Get the content of the header extension.</p>
<p><b>Returns</b></p>
<p>NULL if the packet has no header extension, otherwise a pointer to the packet header extension content.</p> <h3>uint32 RTPPacket::getHdrExtSize () const [inline]</h3>
<p>Get the length (in octets) of the data contained in the header extension. Note that this length does not include the four octets at the beginning of the header extension.</p>

<p><b>Returns</b></p>
<p>0 if the packet has no header extension, otherwise the length.</p>
<p><b>Note</b></p>
<p>0 is a valid value for this field, so <b>RTPPacket::isExtended()</b> should be used.</p> <h3>uint16 RTPPacket::getHdrExtUndefined () const [inline]</h3>
<p>Get the first 16 bits (in network order) of the header of the RTP header extension. Its meaning is undefined at this level.</p>

<p><b>Returns</b></p>
<p>0 if the packet has no header extension, otherwise the first 16 bits of the header extension, in network order.</p>
<p><b>Note</b></p>
<p>0 could be a valid value for the first 16 bits, in that case <b>RTPPacket::isExtended()</b> should be use.</p> <h3>RTPFixedHeader * RTPPacket::getHeader () const [inline], [protected]</h3>
<p>Return low level structure for the header of the packet.</p>
<p><b>Returns</b></p>
<p>RTPFixedHeader pointer to the header of the packet.</p> <h3>const RTPHeaderExt * RTPPacket::getHeaderExt () const [inline], [protected]</h3>
<p>Get a pointer to RTPHeaderExt pointing after the RTP header (fixed part plus contributing sources). No check for for the X bit is done.</p>

<p><b>Returns</b></p>
<p>header extension if present, garbage if not.</p> <h3>uint32 RTPPacket::getHeaderSize () const [inline]</h3>
<p>Get the length of the header, including contributing sources identifiers and header extension, if present.</p>
<p><b>Returns</b></p>
<p>number of octets.</p> <h3>uint8 RTPPacket::getPaddingSize () const [inline]</h3>
<p>Get the number of octets padding the end of the payload section.</p>
<p><b>Returns</b></p>
<p>Padding length in octets.</p> <h3>const uint8 *const RTPPacket::getPayload () const [inline]</h3>
<p><b>Returns</b></p>
<p>pointer to the payload section of the packet.</p> <h3>uint32 RTPPacket::getPayloadSize () const [inline]</h3>
<p><b>Returns</b></p>
<p>length of the payload section, in octets.</p> <h3><b>PayloadType</b> RTPPacket::getPayloadType () const [inline]</h3>
<p><b>Returns</b></p>
<p>value of the PT header field.</p> <h3>uint8 RTPPacket::getProtocolVersion () const [inline]</h3>
<p><b>Returns</b></p>
<p>RTP protocol version of packet.</p> <h3>struct <b>RFC2833Payload</b> * RTPPacket::getRaw2833Payload (void ) [inline]</h3>
<p>Fetch a raw 2833 packet.</p>
<p><b>Returns</b></p>
<p>low level 2833 data structure.</p> <h3>const unsigned char *const RTPPacket::getRawPacket () const [inline]</h3>
<p>Get the raw packet as it will be sent through the network.</p>
<p><b>Returns</b></p>
<p>memory zone where the raw packet structure is stored in.</p> <h3>uint32 RTPPacket::getRawPacketSize () const [inline]</h3>
<p>Get the raw packet length, including header, extension, payload and padding.</p>
<p><b>Returns</b></p>
<p>size of the raw packet structure.</p> <h3>uint32 RTPPacket::getRawPacketSizeSrtp () const [inline]</h3> <h3>uint32 RTPPacket::getRawTimestamp () const [inline], [protected]</h3>
<p>Obtain the absolute timestamp carried in the packet header.</p>
<p><b>Returns</b></p>
<p>32-bit timestamp in host order.</p> <h3>uint16 RTPPacket::getSeqNum () const [inline]</h3>
<p><b>Returns</b></p>
<p>value of the sequence number header field, in host order.</p> <h3>size_t RTPPacket::getSizeOfFixedHeader () const [inline]</h3> <h3>uint32 RTPPacket::getTimestamp () const [inline]</h3>
<p><b>Returns</b></p>
<p>packet timestamp in host order.</p> <h3>bool RTPPacket::isExtended () const [inline]</h3>
<p>Ask whether the packet contains header extensions.</p>
<p><b>Returns</b></p>
<p>true if the header extension bit is 1.</p> <h3>bool RTPPacket::isMarked () const [inline]</h3>
<p>Ask whether the packet is marked (for isntance, is a new talk spurt in some audio profiles).</p>
<p><b>Returns</b></p>
<p>true is the header marker bit is 1.</p> <h3>bool RTPPacket::isPadded () const [inline]</h3>
<p>Ask whether the packet contains padding bytes at the end.</p>
<p><b>Returns</b></p>
<p>true if the header padding bit is 1.</p> <h3>void RTPPacket::reComputePayLength (bool padding)</h3>
<p>Re-compute payload length. This recomputation may be necessary in case of SRTP. We need to decrypt the packet before we can handle padding. See takeInDataPacket in incqueue.cpp</p>

<p><b>Parameters</b></p>
<p><i>padding</i> If true then set padding flag in RTP header and re-compute payloadSize.</p> <h3>void RTPPacket::set2833Duration (uint16 timestamp) [inline]</h3>
<p>Set 2833 duration field.</p>
<p><b>Parameters</b></p>
<p><i>timestamp</i> to use, native host machine byte order.</p> <h3>void RTPPacket::setbuffer (const void * src, size_t len, size_t pos) [inline], [protected]</h3> <h3>void RTPPacket::setExtension (bool e) [inline], [protected]</h3> <h2>Member Data Documentation</h2> <h3>uint16 RTPPacket::cachedSeqNum [protected]</h3>
<p>Packet sequence number in host order.</p> <h3>uint32 RTPPacket::cachedTimestamp [protected]</h3>
<p>Packet timestamp in host order (includes initial shift).</p> <h3>uint32 RTPPacket::payloadSize [protected]</h3>
<p>note: payload (not full packet) size.</p> <h3>uint32 RTPPacket::srtpDataOffset [protected]</h3>
<p>Offset into packet memory pointing to area for SRTP data. This offset points to the memory where the SRTP protect will store the authentication and MKI data.</p> <h3>int32 RTPPacket::srtpLength [protected]</h3>
<p>Lebgth of additional SRTP data. Covers the SRTP authentication and MKI data.</p> <h3>uint32 RTPPacket::total [protected]</h3>
<p>total length, including header, payload and padding</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
