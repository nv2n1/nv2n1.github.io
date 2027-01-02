---
title: "Participant(3)"
name: "participant"
section: "3"
letter: "p"
url: "/docs/linux/man/3-participant/"
description: "Participant – A class of objects representing remote participants (RTP applications) in a multimedia session."
---

<p>Participant – A class of objects representing remote participants (RTP applications) in a multimedia session.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sources.h&gt;</code></pre><p>Inherits SDESItemsHolder.</p><h3>Public Member Functions</h3><pre><code>const std::string &amp; getSDESItem (SDESItemType type) const
Get the value of an SDES item. const std::string &amp; getPRIVPrefix () const
Get the prefix value for the PRIV SDES item. Participant (const std::string &amp;cname)
Construct a new participant. ~Participant ()</code></pre><h3>Friends</h3><p>class ParticipantHandler</p><h2>Detailed Description</h2>
<p>A class of objects representing remote participants (RTP applications) in a multimedia session.</p>
<p>Any RTP socket/queue class that directly or indirectly inherits from <b>QueueRTCPManager</b> (and hence has RTCP support) will represent participants from which any RTP or RTCP packet has been received through a <b>Participant</b> object. These <b>Participant</b> objects are entities such as end systems (user applications, monitors, etc), RTP mixers and RTP translators.</p>

<p><b>Participant</b> objects are identified by a CNAME and provide access to all known data about the source of RTP/RTCP packets, such as the CNAME and any other SDES item. Each participant object is related to one or more synchronization objects (</p>
<p><b>See also</b></p>
<p><b>SyncSource</b>).</p>
<p>If an RTP application based on ccRTP receives packets from itself (for instance, it is included in the destination list), there will be a <b>Participant</b> object that corresponds to the &quot;local participant&quot; (<b>RTPApplication</b>) object.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>Participant::Participant (const std::string &amp; cname)</h3>
<p>Construct a new participant.</p>
<p><b>Parameters</b></p>
<p><i>cname</i> Unique CNAME identifier.</p> <h3>Participant::~Participant ()</h3> <h2>Member Function Documentation</h2> <h3>const std::string &amp; Participant::getPRIVPrefix () const [inline]</h3>
<p>Get the prefix value for the PRIV SDES item.</p>
<p><b>Returns</b></p>
<p>PRIV SDES item prefix as a string.</p>
<p><b>Return values</b></p>
<p><i>empty</i> string when no PRIV SDES item has been received from this source.</p> <h3>const std::string &amp; Participant::getSDESItem (<b>SDESItemType</b> type) const [inline]</h3>
<p>Get the value of an SDES item. For instance, getSDESItem(SDESItemTypeCNAME), return the CNAME of this <b>Participant</b>.</p>

<p><b>Parameters</b></p>
<p><i>type</i> type of SDES item to get value of.</p>
<p><b>Returns</b></p>
<p>value of the SDES item as a string.</p>
<p><b>Return values</b></p>
<p><i>empty</i> string when the value is not known (no RTCP packet with the requested SDES item has been received from this source).</p>
<p><b>Examples</b> <br/> <b>ccrtptest.cpp</b>, and <b>rtplisten.cpp</b>.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>friend class <b>ParticipantHandler</b> [friend]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
