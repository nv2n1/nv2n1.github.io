---
title: "DynamicPayloadFormat(3)"
name: "dynamicpayloadformat"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dynamicpayloadformat/"
description: "DynamicPayloadFormat – Dynamic payload format objects."
---

<p>DynamicPayloadFormat – Dynamic payload format objects.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;formats.h&gt;</code></pre><p>Inherits PayloadFormat.</p><h3>Public Member Functions</h3><p>DynamicPayloadFormat (PayloadType type, uint32 rate) Constructor.</p><p>Public Member Functions inherited from PayloadFormat PayloadType getPayloadType () const Get payload type numeric identifier carried in RTP packets. uint32 getRTPClockRate () const Get RTP clock rate for this payload format.</p><h3>Additional Inherited Members</h3><p>Protected Member Functions inherited from PayloadFormat PayloadFormat () PayloadFormat must not be used but as base class. virtual ~PayloadFormat () PayloadFormat must not be used but as base class. void setPayloadType (PayloadType pt) Set payload type numeric identifier carried in RTP packets. void setRTPClockRate (uint32 rate) Set RTP clock rate.</p><p>Static Protected Attributes inherited from PayloadFormat static const uint32 defaultRTPClockRate</p><h2>Detailed Description</h2>
<p>Dynamic payload format objects.</p>
<p>Class of payload formats objects for payload types dynamically negotiated. Because these payloads do not have a fix RTP clock rate assigned, it must be specified to the constructor. This class will be used by applications that support dynamic payload negotiation.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>DynamicPayloadFormat::DynamicPayloadFormat (<b>PayloadType</b> type, uint32 rate)</h3>
<p>Constructor. Builds a dynamic payload format from payload numeric identifier and the corresponding RTP clock rate.</p>

<p><b>Parameters</b></p>
<p><i>type</i> payload type numeric identifier.
<br/>
<i>rate</i> RTP clock rate.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
