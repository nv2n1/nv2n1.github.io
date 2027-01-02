---
title: "PayloadFormat(3)"
name: "payloadformat"
section: "3"
letter: "p"
url: "/docs/linux/man/3-payloadformat/"
description: "PayloadFormat – Base payload format class."
---

<p>PayloadFormat – Base payload format class.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;formats.h&gt;</code></pre><p>Inherited by DynamicPayloadFormat, and StaticPayloadFormat.</p><h3>Public Member Functions</h3><p>PayloadType getPayloadType () const Get payload type numeric identifier carried in RTP packets. uint32 getRTPClockRate () const Get RTP clock rate for this payload format.</p><h3>Protected Member Functions</h3><p>PayloadFormat () PayloadFormat must not be used but as base class. virtual ~PayloadFormat () PayloadFormat must not be used but as base class. void setPayloadType (PayloadType pt) Set payload type numeric identifier carried in RTP packets. void setRTPClockRate (uint32 rate) Set RTP clock rate.</p><h3>Static Protected Attributes</h3><p>static const uint32 defaultRTPClockRate</p><h2>Detailed Description</h2>
<p>Base payload format class.</p>
<p>The properties of a payload format that, as an RTP stack, ccRTP takes into account are the payload type (numeric identifier) and the RTP clock rate.</p>

<p>This is a base class for both <b>StaticPayloadFormat</b> and <b>DynamicPayloadFormat</b>.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>PayloadFormat::PayloadFormat () [inline], [protected]</h3>
<p><b>PayloadFormat</b> must not be used but as base class.</p> <h3>virtual PayloadFormat::~PayloadFormat () [inline], [protected], [virtual]</h3>
<p><b>PayloadFormat</b> must not be used but as base class.</p> <h2>Member Function Documentation</h2> <h3><b>PayloadType</b> PayloadFormat::getPayloadType () const [inline]</h3>
<p>Get payload type numeric identifier carried in RTP packets.</p>
<p><b>Returns</b></p>
<p>payload type numeric identifier.</p> <h3>uint32 PayloadFormat::getRTPClockRate () const [inline]</h3>
<p>Get RTP clock rate for this payload format. Note this method provides the RTP clock rate (for the timestamp in RTP data packets headers), which is not necessarily the same as the codec clock rate.</p>

<p><b>Returns</b></p>
<p>RTP clock rate in Hz.</p> <h3>void PayloadFormat::setPayloadType (<b>PayloadType</b> pt) [inline], [protected]</h3>
<p>Set payload type numeric identifier carried in RTP packets.</p>
<p><b>Parameters</b></p>
<p><i>pt</i> payload type number.</p> <h3>void PayloadFormat::setRTPClockRate (uint32 rate) [inline], [protected]</h3>
<p>Set RTP clock rate.</p>
<p><b>Parameters</b></p>
<p><i>rate</i> RTP clock rate in Hz.</p> <h2>Member Data Documentation</h2> <h3>const uint32 PayloadFormat::defaultRTPClockRate [static], [protected]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
