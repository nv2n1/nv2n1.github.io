---
title: "rtppkt.h(3)"
name: "rtppkt-h"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtppkt-h/"
description: "rtppkt.h – RTP packets handling."
---

<p>rtppkt.h – RTP packets handling.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ccrtp/base.h&gt;
#include &lt;ccrtp/formats.h&gt;
#include &lt;ccrtp/CryptoContext.h&gt;</code></pre><h3>Classes</h3><p>class RTPPacket A base class for both IncomingRTPPkt and OutgoingRTPPkt. struct RTPPacket::RFC2833Payload a structure defining RFC2833 Telephony events. class OutgoingRTPPkt RTP packets being sent. class IncomingRTPPkt RTP packets received from other participants.</p><h2>Detailed Description</h2>
<p>RTP packets handling.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
