---
title: "RTPPacket_RFC2833Payload(3)"
name: "rtppacket_rfc2833payload"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtppacket_rfc2833payload/"
description: "RTPPacket::RFC2833Payload – a structure defining RFC2833 Telephony events."
---

<p>RTPPacket::RFC2833Payload – a structure defining RFC2833 Telephony events.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rtppkt.h&gt;</code></pre><h3>Public Attributes</h3><p>uint8 event: 8 bool ebit: 1 bool rbit: 1 uint8 vol: 6 uint16 duration: 16</p><h2>Detailed Description</h2>
<p>a structure defining RFC2833 Telephony events.</p>
<p>structure to define RFC2833 telephony events in RTP. You can use this by recasing the pointer returned by <b>getPayload()</b>.</p> <h2>Member Data Documentation</h2> <h3>uint16 RTPPacket::RFC2833Payload::duration</h3> <h3>bool RTPPacket::RFC2833Payload::ebit</h3> <h3>uint8 RTPPacket::RFC2833Payload::event</h3> <h3>bool RTPPacket::RFC2833Payload::rbit</h3> <h3>uint8 RTPPacket::RFC2833Payload::vol</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
