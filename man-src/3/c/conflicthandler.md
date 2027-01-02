---
title: "ConflictHandler(3)"
name: "conflicthandler"
section: "3"
letter: "c"
url: "/docs/linux/man/3-conflicthandler/"
description: "ConflictHandler – To track addresses of sources conflicting with the local one."
---

<p>ConflictHandler – To track addresses of sources conflicting with the local one.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iqueue.h&gt;</code></pre><p>Inherited by MembershipBookkeeping.</p><h3>Classes</h3><p>struct ConflictingTransportAddress</p><h3>Public Member Functions</h3><pre><code>ConflictingTransportAddress * searchDataConflict (InetAddress na, tpport_t dtp)
ConflictingTransportAddress * searchControlConflict (InetAddress na, tpport_t ctp)
void updateConflict (ConflictingTransportAddress &amp;ca)
void addConflict (const InetAddress &amp;na, tpport_t dtp, tpport_t ctp)</code></pre><h3>Protected Member Functions</h3><pre><code>ConflictHandler ()
virtual ~ConflictHandler ()</code></pre><h3>Protected Attributes</h3><p>ConflictingTransportAddress * firstConflict ConflictingTransportAddress * lastConflict</p><h2>Detailed Description</h2>
<p>To track addresses of sources conflicting with the local one.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>ConflictHandler::ConflictHandler () [inline], [protected]</h3> <h3>virtual ConflictHandler::~ConflictHandler () [inline], [protected], [virtual]</h3> <h2>Member Function Documentation</h2> <h3>void ConflictHandler::addConflict (const InetAddress &amp; na, tpport_t dtp, tpport_t ctp)</h3> <h3><b>ConflictingTransportAddress</b> * ConflictHandler::searchControlConflict (InetAddress na, tpport_t ctp)</h3>
<p><b>Parameters</b></p>
<p><i>na</i> Inet network address.
<br/>
<i>ctp</i> Data transport port.</p> <h3><b>ConflictingTransportAddress</b> * ConflictHandler::searchDataConflict (InetAddress na, tpport_t dtp)</h3>
<p><b>Parameters</b></p>
<p><i>na</i> Inet network address.
<br/>
<i>dtp</i> Data transport port.</p> <h3>void ConflictHandler::updateConflict (<b>ConflictingTransportAddress</b> &amp; ca) [inline]</h3> <h2>Member Data Documentation</h2> <h3><b>ConflictingTransportAddress</b>* ConflictHandler::firstConflict [protected]</h3> <h3><b>ConflictingTransportAddress</b> * ConflictHandler::lastConflict [protected]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
