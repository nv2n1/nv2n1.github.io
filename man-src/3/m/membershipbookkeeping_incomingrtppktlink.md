---
title: "MembershipBookkeeping_IncomingRTPPktLink(3)"
name: "membershipbookkeeping_incomingrtppktlink"
section: "3"
letter: "m"
url: "/docs/linux/man/3-membershipbookkeeping_incomingrtppktlink/"
description: "MembershipBookkeeping::IncomingRTPPktLink – Incoming RTP data packets control structure within the incoming packet queue class."
---

<p>MembershipBookkeeping::IncomingRTPPktLink – Incoming RTP data packets control structure within the incoming packet queue class.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iqueue.h&gt;</code></pre><h3>Public Member Functions</h3><pre><code>IncomingRTPPktLink (IncomingRTPPkt *pkt, SyncSourceLink *sLink, struct timeval &amp;recv_ts, uint32 shifted_ts, IncomingRTPPktLink *sp, IncomingRTPPktLink *sn, IncomingRTPPktLink *p, IncomingRTPPktLink *n)
~IncomingRTPPktLink ()
SyncSourceLink * getSourceLink () const
void setSourceLink (SyncSourceLink *src)
IncomingRTPPktLink * getNext () const
void setNext (IncomingRTPPktLink *nl)
IncomingRTPPktLink * getPrev () const
void setPrev (IncomingRTPPktLink *pl)
IncomingRTPPktLink * getSrcNext () const
void setSrcNext (IncomingRTPPktLink *sn)
IncomingRTPPktLink * getSrcPrev () const
void setSrcPrev (IncomingRTPPktLink *sp)
IncomingRTPPkt * getPacket () const
void setPacket (IncomingRTPPkt *pkt)
void setRecvTime (const timeval &amp;t)
Set the time this packet was received at. timeval getRecvTime () const
Get the time this packet was received at. uint32 getTimestamp () const
Get timestamp of this packet. void setTimestamp (uint32 ts)</code></pre><h3>Public Attributes</h3><p>IncomingRTPPkt * packet SyncSourceLink * sourceLink IncomingRTPPktLink * prev IncomingRTPPktLink * next IncomingRTPPktLink * srcPrev IncomingRTPPktLink * srcNext struct timeval receptionTime uint32 shiftedTimestamp</p><h2>Detailed Description</h2>
<p>Incoming RTP data packets control structure within the incoming packet queue class.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>MembershipBookkeeping::IncomingRTPPktLink::IncomingRTPPktLink (<b>IncomingRTPPkt</b> * pkt, <b>SyncSourceLink</b> * sLink, struct timeval &amp; recv_ts, uint32 shifted_ts, IncomingRTPPktLink * sp, IncomingRTPPktLink * sn, IncomingRTPPktLink * p, IncomingRTPPktLink * n) [inline]</h3> <h3>MembershipBookkeeping::IncomingRTPPktLink::~IncomingRTPPktLink () [inline]</h3> <h2>Member Function Documentation</h2> <h3><b>IncomingRTPPktLink</b> * MembershipBookkeeping::IncomingRTPPktLink::getNext () const [inline]</h3> <h3><b>IncomingRTPPkt</b> * MembershipBookkeeping::IncomingRTPPktLink::getPacket () const [inline]</h3> <h3><b>IncomingRTPPktLink</b> * MembershipBookkeeping::IncomingRTPPktLink::getPrev () const [inline]</h3> <h3>timeval MembershipBookkeeping::IncomingRTPPktLink::getRecvTime () const [inline]</h3>
<p>Get the time this packet was received at.</p> <h3><b>SyncSourceLink</b> * MembershipBookkeeping::IncomingRTPPktLink::getSourceLink () const [inline]</h3> <h3><b>IncomingRTPPktLink</b> * MembershipBookkeeping::IncomingRTPPktLink::getSrcNext () const [inline]</h3> <h3><b>IncomingRTPPktLink</b> * MembershipBookkeeping::IncomingRTPPktLink::getSrcPrev () const [inline]</h3> <h3>uint32 MembershipBookkeeping::IncomingRTPPktLink::getTimestamp () const [inline]</h3>
<p>Get timestamp of this packet. The timestamp of incoming packets is filtered so that the timestamp this method provides for the first packet received from every source starts from 0.</p>

<p><b>Returns</b></p>
<p>32 bit timestamp starting from 0 for each source.</p> <h3>void MembershipBookkeeping::IncomingRTPPktLink::setNext (<b>IncomingRTPPktLink</b> * nl) [inline]</h3> <h3>void MembershipBookkeeping::IncomingRTPPktLink::setPacket (<b>IncomingRTPPkt</b> * pkt) [inline]</h3> <h3>void MembershipBookkeeping::IncomingRTPPktLink::setPrev (<b>IncomingRTPPktLink</b> * pl) [inline]</h3> <h3>void MembershipBookkeeping::IncomingRTPPktLink::setRecvTime (const timeval &amp; t) [inline]</h3>
<p>Set the time this packet was received at.</p>
<p><b>Parameters</b></p>
<p><i>t</i> time of reception.</p>
<p><b>Note</b></p>
<p>this has almost nothing to do with the 32-bit timestamp contained in the packet header.</p> <h3>void MembershipBookkeeping::IncomingRTPPktLink::setSourceLink (<b>SyncSourceLink</b> * src) [inline]</h3> <h3>void MembershipBookkeeping::IncomingRTPPktLink::setSrcNext (<b>IncomingRTPPktLink</b> * sn) [inline]</h3> <h3>void MembershipBookkeeping::IncomingRTPPktLink::setSrcPrev (<b>IncomingRTPPktLink</b> * sp) [inline]</h3> <h3>void MembershipBookkeeping::IncomingRTPPktLink::setTimestamp (uint32 ts) [inline]</h3> <h2>Member Data Documentation</h2> <h3><b>IncomingRTPPktLink</b> * MembershipBookkeeping::IncomingRTPPktLink::next</h3> <h3><b>IncomingRTPPkt</b>* MembershipBookkeeping::IncomingRTPPktLink::packet</h3> <h3><b>IncomingRTPPktLink</b>* MembershipBookkeeping::IncomingRTPPktLink::prev</h3> <h3>struct timeval MembershipBookkeeping::IncomingRTPPktLink::receptionTime</h3> <h3>uint32 MembershipBookkeeping::IncomingRTPPktLink::shiftedTimestamp</h3> <h3><b>SyncSourceLink</b>* MembershipBookkeeping::IncomingRTPPktLink::sourceLink</h3> <h3><b>IncomingRTPPktLink</b> * MembershipBookkeeping::IncomingRTPPktLink::srcNext</h3> <h3><b>IncomingRTPPktLink</b>* MembershipBookkeeping::IncomingRTPPktLink::srcPrev</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
