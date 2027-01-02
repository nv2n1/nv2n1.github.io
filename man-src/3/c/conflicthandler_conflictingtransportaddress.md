---
title: "ConflictHandler_ConflictingTransportAddress(3)"
name: "conflicthandler_conflictingtransportaddress"
section: "3"
letter: "c"
url: "/docs/linux/man/3-conflicthandler_conflictingtransportaddress/"
description: "ConflictHandler::ConflictingTransportAddress"
---

<p>ConflictHandler::ConflictingTransportAddress</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iqueue.h&gt;</code></pre><h3>Public Member Functions</h3><p>ConflictingTransportAddress (InetAddress na, tpport_t dtp, tpport_t ctp) void setNext (ConflictingTransportAddress *nc) const InetAddress &amp; getNetworkAddress () const tpport_t getDataTransportPort () const tpport_t getControlTransportPort () const</p><h3>Public Attributes</h3><p>InetAddress networkAddress tpport_t dataTransportPort tpport_t controlTransportPort ConflictingTransportAddress * next timeval lastPacketTime</p><h2>Constructor &amp; Destructor Documentation</h2> <h3>ConflictHandler::ConflictingTransportAddress::ConflictingTransportAddress (InetAddress na, tpport_t dtp, tpport_t ctp)</h3> <h2>Member Function Documentation</h2> <h3>tpport_t ConflictHandler::ConflictingTransportAddress::getControlTransportPort () const [inline]</h3> <h3>tpport_t ConflictHandler::ConflictingTransportAddress::getDataTransportPort () const [inline]</h3> <h3>const InetAddress &amp; ConflictHandler::ConflictingTransportAddress::getNetworkAddress () const [inline]</h3> <h3>void ConflictHandler::ConflictingTransportAddress::setNext (<b>ConflictingTransportAddress</b> * nc) [inline]</h3> <h2>Member Data Documentation</h2> <h3>tpport_t ConflictHandler::ConflictingTransportAddress::controlTransportPort</h3> <h3>tpport_t ConflictHandler::ConflictingTransportAddress::dataTransportPort</h3> <h3>timeval ConflictHandler::ConflictingTransportAddress::lastPacketTime</h3> <h3>InetAddress ConflictHandler::ConflictingTransportAddress::networkAddress</h3> <h3><b>ConflictingTransportAddress</b>* ConflictHandler::ConflictingTransportAddress::next</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
