---
title: "DestinationListHandler_TransportAddress(3)"
name: "destinationlisthandler_transportaddress"
section: "3"
letter: "d"
url: "/docs/linux/man/3-destinationlisthandler_transportaddress/"
description: "DestinationListHandler::TransportAddress"
---

<p>DestinationListHandler::TransportAddress</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;oqueue.h&gt;</code></pre><h3>Public Member Functions</h3><p>TransportAddress (InetAddress na, tpport_t dtp, tpport_t ctp) const InetAddress &amp; getNetworkAddress () const tpport_t getDataTransportPort () const tpport_t getControlTransportPort () const</p><h3>Public Attributes</h3><p>InetAddress networkAddress tpport_t dataTransportPort tpport_t controlTransportPort</p><h2>Constructor &amp; Destructor Documentation</h2> <h3>DestinationListHandler::TransportAddress::TransportAddress (InetAddress na, tpport_t dtp, tpport_t ctp) [inline]</h3> <h2>Member Function Documentation</h2> <h3>tpport_t DestinationListHandler::TransportAddress::getControlTransportPort () const [inline]</h3> <h3>tpport_t DestinationListHandler::TransportAddress::getDataTransportPort () const [inline]</h3> <h3>const InetAddress &amp; DestinationListHandler::TransportAddress::getNetworkAddress () const [inline]</h3> <h2>Member Data Documentation</h2> <h3>tpport_t DestinationListHandler::TransportAddress::controlTransportPort</h3> <h3>tpport_t DestinationListHandler::TransportAddress::dataTransportPort</h3> <h3>InetAddress DestinationListHandler::TransportAddress::networkAddress</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
