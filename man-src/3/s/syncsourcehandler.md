---
title: "SyncSourceHandler(3)"
name: "syncsourcehandler"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syncsourcehandler/"
description: "SyncSourceHandler – SyncSource objects modification methods."
---

<p>SyncSourceHandler – <b>SyncSource</b> objects modification methods.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iqueue.h&gt;</code></pre><p>Inherited by MembershipBookkeeping.</p><h3>Public Member Functions</h3><pre><code>void * getLink (const SyncSource &amp;source) const
This requires SyncSource - SyncSourceHandler friendship. void setLink (SyncSource &amp;source, void *link)
void setParticipant (SyncSource &amp;source, Participant &amp;p)
void setState (SyncSource &amp;source, SyncSource::State ns)
void setSender (SyncSource &amp;source, bool active)
void setDataTransportPort (SyncSource &amp;source, tpport_t p)
void setControlTransportPort (SyncSource &amp;source, tpport_t p)
void setNetworkAddress (SyncSource &amp;source, InetAddress addr)</code></pre><h3>Protected Member Functions</h3><pre><code>SyncSourceHandler ()
virtual ~SyncSourceHandler ()</code></pre><h2>Detailed Description</h2>
<p><b>SyncSource</b> objects modification methods.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>SyncSourceHandler::SyncSourceHandler () [inline], [protected]</h3> <h3>virtual SyncSourceHandler::~SyncSourceHandler () [inline], [protected], [virtual]</h3> <h2>Member Function Documentation</h2> <h3>void * SyncSourceHandler::getLink (const <b>SyncSource</b> &amp; source) const [inline]</h3>
<p>This requires <b>SyncSource</b> - <b>SyncSourceHandler</b> friendship. Get the SyncSourceLink corresponding to a <b>SyncSource</b> object.</p> <h3>void SyncSourceHandler::setControlTransportPort (<b>SyncSource</b> &amp; source, tpport_t p) [inline]</h3> <h3>void SyncSourceHandler::setDataTransportPort (<b>SyncSource</b> &amp; source, tpport_t p) [inline]</h3> <h3>void SyncSourceHandler::setLink (<b>SyncSource</b> &amp; source, void * link) [inline]</h3> <h3>void SyncSourceHandler::setNetworkAddress (<b>SyncSource</b> &amp; source, InetAddress addr) [inline]</h3> <h3>void SyncSourceHandler::setParticipant (<b>SyncSource</b> &amp; source, <b>Participant</b> &amp; p) [inline]</h3> <h3>void SyncSourceHandler::setSender (<b>SyncSource</b> &amp; source, bool active) [inline]</h3> <h3>void SyncSourceHandler::setState (<b>SyncSource</b> &amp; source, <b>SyncSource::State</b> ns) [inline]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
