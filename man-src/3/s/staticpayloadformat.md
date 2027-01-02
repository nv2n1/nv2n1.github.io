---
title: "StaticPayloadFormat(3)"
name: "staticpayloadformat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-staticpayloadformat/"
description: "StaticPayloadFormat – Static payload format objects."
---

<p>StaticPayloadFormat – Static payload format objects.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;formats.h&gt;</code></pre><p>Inherits PayloadFormat.</p><h3>Public Member Functions</h3><p>StaticPayloadFormat (StaticPayloadType type) Constructor.</p><p>Public Member Functions inherited from PayloadFormat PayloadType getPayloadType () const Get payload type numeric identifier carried in RTP packets. uint32 getRTPClockRate () const Get RTP clock rate for this payload format.</p><h3>Additional Inherited Members</h3><p>Protected Member Functions inherited from PayloadFormat PayloadFormat () PayloadFormat must not be used but as base class. virtual ~PayloadFormat () PayloadFormat must not be used but as base class. void setPayloadType (PayloadType pt) Set payload type numeric identifier carried in RTP packets. void setRTPClockRate (uint32 rate) Set RTP clock rate.</p><p>Static Protected Attributes inherited from PayloadFormat static const uint32 defaultRTPClockRate</p><h2>Detailed Description</h2>
<p>Static payload format objects.</p>
<p>Class of payload formats objects for payload types statically assigned. Because these payloads have an RTP clock rate assigned, it is not specified to the constructor. A call to <b>StaticPayloadFormat(sptPCMU)</b> will set the proper clock rate and any other parameters for that static payload type.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p>
<p><b>Examples</b> <br/> <b>audiorx.cpp</b>, <b>audiotx.cpp</b>, <b>rtpduphello.cpp</b>, <b>rtphello.cpp</b>, <b>rtplisten.cpp</b>, and <b>rtpsend.cpp</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>StaticPayloadFormat::StaticPayloadFormat (<b>StaticPayloadType</b> type)</h3>
<p>Constructor. Builds a payload format from a static payload binding identifier, assigning the numeric identifier and RTP clock rate statically bounded.</p>

<p><b>Parameters</b></p>
<p><i>type</i> Numeric identifier in the range 0-96.</p>
<p><b>Note</b></p>
<p>some identifiers are reserved.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
