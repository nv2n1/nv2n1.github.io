---
title: "iqueue.h(3)"
name: "iqueue-h"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iqueue-h/"
description: "iqueue.h – Generic RTP input queues."
---

<p>iqueue.h – Generic RTP input queues.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ccrtp/queuebase.h&gt;
#include &lt;ccrtp/CryptoContext.h&gt;
#include &lt;list&gt;</code></pre><h3>Classes</h3><p>class Members members and senders accounting class SyncSourceHandler SyncSource objects modification methods. class ParticipantHandler Participant objects modification methods. class ApplicationHandler Application objects modification methods. class ConflictHandler To track addresses of sources conflicting with the local one. struct ConflictHandler::ConflictingTransportAddress class MembershipBookkeeping Controls the group membership in the current session. struct MembershipBookkeeping::IncomingRTPPktLink Incoming RTP data packets control structure within the incoming packet queue class. struct MembershipBookkeeping::SyncSourceLink Synchronization Source internal handler within the incoming packets queue. class IncomingDataQueue Queue for incoming RTP data packets in an RTP session. class IncomingDataQueue::SyncSourcesIterator iterator through the list of synchronizations sources in this session</p><h2>Detailed Description</h2>
<p>Generic RTP input queues.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
