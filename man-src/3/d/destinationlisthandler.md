---
title: "DestinationListHandler(3)"
name: "destinationlisthandler"
section: "3"
letter: "d"
url: "/docs/linux/man/3-destinationlisthandler/"
description: "DestinationListHandler – This class handles a list of destination addresses."
---

<p>DestinationListHandler – This class handles a list of destination addresses.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;oqueue.h&gt;</code></pre><p>Inherited by OutgoingDataQueue [protected].</p><h3>Classes</h3><p>struct TransportAddress</p><h3>Public Member Functions</h3><p>DestinationListHandler () ~DestinationListHandler () bool isSingleDestination () const Get whether there is only a destination in the list. TransportAddress * getFirstDestination () const void lockDestinationList () const void unlockDestinationList () const</p><h3>Protected Member Functions</h3><p>void writeLockDestinationList () const bool addDestinationToList (const InetAddress &amp;ia, tpport_t data, tpport_t control) Locks the object before modifying it. bool removeDestinationFromList (const InetAddress &amp;ia, tpport_t dataPort, tpport_t controlPort) Locks the object before modifying it.</p><h3>Protected Attributes</h3><p>std::list&lt; TransportAddress * &gt; destList</p><h2>Detailed Description</h2>
<p>This class handles a list of destination addresses.</p>
<p>Stores network addresses as InetAddress objects.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>DestinationListHandler::DestinationListHandler ()</h3> <h3>DestinationListHandler::~DestinationListHandler ()</h3> <h2>Member Function Documentation</h2> <h3>bool DestinationListHandler::addDestinationToList (const InetAddress &amp; ia, tpport_t data, tpport_t control) [protected]</h3>
<p>Locks the object before modifying it.</p> <h3><b>TransportAddress</b> * DestinationListHandler::getFirstDestination () const [inline]</h3> <h3>bool DestinationListHandler::isSingleDestination () const [inline]</h3>
<p>Get whether there is only a destination in the list.</p> <h3>void DestinationListHandler::lockDestinationList () const [inline]</h3> <h3>bool DestinationListHandler::removeDestinationFromList (const InetAddress &amp; ia, tpport_t dataPort, tpport_t controlPort) [protected]</h3>
<p>Locks the object before modifying it.</p> <h3>void DestinationListHandler::unlockDestinationList () const [inline]</h3> <h3>void DestinationListHandler::writeLockDestinationList () const [inline], [protected]</h3> <h2>Member Data Documentation</h2> <h3>std::list&lt;<b>TransportAddress</b>*&gt; DestinationListHandler::destList [protected]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
