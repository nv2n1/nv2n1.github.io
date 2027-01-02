---
title: "sources.h(3)"
name: "sources-h"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sources-h/"
description: "sources.h – Sources of synchronization and participants related clases."
---

<p>sources.h – Sources of synchronization and participants related clases.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string&gt;
#include &lt;ccrtp/rtcppkt.h&gt;
#include &lt;cstddef&gt;</code></pre><h3>Classes</h3><p>class SDESItemsHolder Holds the SDES items and related information from a participant in an RTP application. class Participant A class of objects representing remote participants (RTP applications) in a multimedia session. class SyncSource Synchronization source in an RTP session. class RTPApplication An RTP application, holding identifying RTCP SDES item values. class RTPApplication::ParticipantsIterator Iterator through the list of participants in this session.</p><h3>Functions</h3><p>__EXPORT RTPApplication &amp; defaultApplication () Get the RTPApplication object for the default"application(theonlyoneusedbycommonapplications-thosethatonlyimplementoneRTP application).</p><h2>Detailed Description</h2>
<p>Sources of synchronization and participants related clases.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
