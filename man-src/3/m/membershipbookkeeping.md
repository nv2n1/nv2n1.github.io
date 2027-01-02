---
title: "MembershipBookkeeping(3)"
name: "membershipbookkeeping"
section: "3"
letter: "m"
url: "/docs/linux/man/3-membershipbookkeeping/"
description: "MembershipBookkeeping – Controls the group membership in the current session."
---

<p>MembershipBookkeeping – Controls the group membership in the current session.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iqueue.h&gt;</code></pre><p>Inherits SyncSourceHandler, ParticipantHandler, ApplicationHandler, ConflictHandler, and Members.</p><p>Inherited by IncomingDataQueue [protected].</p><h3>Classes</h3><p>struct IncomingRTPPktLink Incoming RTP data packets control structure within the incoming packet queue class. struct SyncSourceLink Synchronization Source internal handler within the incoming packets queue.</p><h3>Public Member Functions</h3><pre><code>size_t getDefaultMembersHashSize ()
Public Member Functions inherited from SyncSourceHandler
void * getLink (const SyncSource &amp;source) const
This requires SyncSource - SyncSourceHandler friendship. void setLink (SyncSource &amp;source, void *link)
void setParticipant (SyncSource &amp;source, Participant &amp;p)
void setState (SyncSource &amp;source, SyncSource::State ns)
void setSender (SyncSource &amp;source, bool active)
void setDataTransportPort (SyncSource &amp;source, tpport_t p)
void setControlTransportPort (SyncSource &amp;source, tpport_t p)
void setNetworkAddress (SyncSource &amp;source, InetAddress addr)
Public Member Functions inherited from ParticipantHandler
void setSDESItem (Participant *part, SDESItemType item, const std::string &amp;val)
void setPRIVPrefix (Participant *part, const std::string val)
Public Member Functions inherited from ApplicationHandler
void addParticipant (RTPApplication &amp;app, Participant &amp;part)
void removeParticipant (RTPApplication &amp;app, RTPApplication::ParticipantLink *pl)
Public Member Functions inherited from ConflictHandler
ConflictingTransportAddress * searchDataConflict (InetAddress na, tpport_t dtp)
ConflictingTransportAddress * searchControlConflict (InetAddress na, tpport_t ctp)
void updateConflict (ConflictingTransportAddress &amp;ca)
void addConflict (const InetAddress &amp;na, tpport_t dtp, tpport_t ctp)</code></pre><h3>Protected Member Functions</h3><pre><code>MembershipBookkeeping (uint32 initialSize=defaultMembersHashSize)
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
Protected Member Functions inherited from SyncSourceHandler
SyncSourceHandler ()
virtual ~SyncSourceHandler ()
Protected Member Functions inherited from ParticipantHandler
ParticipantHandler ()
virtual ~ParticipantHandler ()
Protected Member Functions inherited from ApplicationHandler
ApplicationHandler ()
virtual ~ApplicationHandler ()
Protected Member Functions inherited from ConflictHandler
ConflictHandler ()
virtual ~ConflictHandler ()</code></pre><h3>Static Protected Attributes</h3><p>static const size_t defaultMembersHashSize static const uint32 SEQNUMMOD</p><h3>Additional Inherited Members</h3><p>Protected Attributes inherited from ConflictHandler ConflictingTransportAddress * firstConflict ConflictingTransportAddress * lastConflict</p><h2>Detailed Description</h2>
<p>Controls the group membership in the current session.</p>
<p>For now, this class implements only a hash table of members, but its design and relation with other classes is intented to support group membership sampling in case scalability problems arise.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>MembershipBookkeeping::MembershipBookkeeping (uint32 initialSize = <b>defaultMembersHashSize</b><b>)</b> [protected]<b></b></h3>
<p>The initial size is a hint to allocate the resources needed in order to keep the members' identifiers and associated information. Although ccRTP will reallocate resources when it becomes necessary, a good hint may save a lot of unpredictable time penalties.</p>

<p><b>Parameters</b></p>
<p><i>initialSize</i> an estimation of how many participants the session will consist of.</p> <h3>virtual MembershipBookkeeping::~MembershipBookkeeping () [inline], [protected], [virtual]</h3>
<p>Purges all RTPSource structures created during the session, as well as the hash table and the list of sources.</p> <h2>Member Function Documentation</h2> <h3>bool MembershipBookkeeping::BYESource (uint32 ssrc) [protected]</h3>
<p>Mark the source identified by ssrc as having sent a BYE packet. It is not deleted until a timeout expires, so that in case some packets from this source arrive a bit later the source is not inserted again in the table of known sources.</p>

<p><b>Returns</b></p>
<p>true if the source had been previously identified. false if it was not in the table of known sources.</p> <h3>size_t MembershipBookkeeping::getDefaultMembersHashSize () [inline]</h3> <h3><b>SyncSourceLink</b> * MembershipBookkeeping::getFirst () [inline], [protected]</h3> <h3><b>SyncSourceLink</b> * MembershipBookkeeping::getLast () [inline], [protected]</h3> <h3><b>SyncSourceLink</b> * MembershipBookkeeping::getLink (const <b>SyncSource</b> &amp; source) const [inline], [protected]</h3> <h3>uint32 MembershipBookkeeping::getMembersCount () [inline], [protected]</h3> <h3>uint32 MembershipBookkeeping::getSendersCount () [inline], [protected]</h3> <h3><b>SyncSourceLink</b> * MembershipBookkeeping::getSourceBySSRC (uint32 ssrc, bool &amp; created) [protected]</h3>
<p>Get the description of a source by its ssrc identifier.</p>
<p><b>Parameters</b></p>
<p><i>ssrc</i> SSRC identifier, in host order.
<br/>
<i>created</i> whether a new source has been created.</p>
<p><b>Returns</b></p>
<p>Pointer to the <b>SyncSource</b> object identified by ssrc.</p> <h3>bool MembershipBookkeeping::isMine (const <b>SyncSource</b> &amp; source) const [inline], [protected]</h3>
<p>Get whether a synchronization source is recorded in this membership controller.</p> <h3>bool MembershipBookkeeping::isRegistered (uint32 ssrc) [protected]</h3>
<p>Returns whether there is already a synchronizacion source with &quot;ssrc&quot; SSRC identifier.</p> <h3>bool MembershipBookkeeping::removeSource (uint32 ssrc) [protected]</h3>
<p>Remove the description of the source identified by ssrc.</p>
<p><b>Returns</b></p>
<p>whether the source has been actually removed or it did not exist.</p> <h3>void MembershipBookkeeping::setMembersCount (uint32 n) [inline], [protected]</h3> <h2>Member Data Documentation</h2> <h3>const size_t MembershipBookkeeping::defaultMembersHashSize [static], [protected]</h3> <h3>const uint32 MembershipBookkeeping::SEQNUMMOD [static], [protected]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
