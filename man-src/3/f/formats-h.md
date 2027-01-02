---
title: "formats.h(3)"
name: "formats-h"
section: "3"
letter: "f"
url: "/docs/linux/man/3-formats-h/"
description: "formats.h – Payload types and formats."
---

<p>formats.h – Payload types and formats.</p>
 <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>class PayloadFormat Base payload format class. class StaticPayloadFormat Static payload format objects. class DynamicPayloadFormat Dynamic payload format objects.</p><h3>Typedefs</h3><pre><code>typedef uint8 PayloadType
RTP payload type numeric identifier.</code></pre><h3>Enumerations</h3><p>enum StaticPayloadType { sptPCMU = 0, firstStaticPayloadType = sptPCMU, sptG726_32 = 2, sptGSM, sptG723, sptDVI4_8000, sptDVI4_16000, sptLPC, sptPCMA, sptG722, sptL16_DUAL, sptL16_MONO, sptQCELP, sptMPA = 14, sptG728, sptDVI4_11025, sptDVI4_22050, sptG729, lastStaticAudioPayloadType = sptG729, sptCELB = 25, sptJPEG, sptNV = 28, sptH261 = 31, sptMPV, sptMP2T, sptH263, lastStaticPayloadType = sptH263 } RTP static payload types (default bindings) defined in the AVP profile.</p><h3>Variables</h3><p>const PayloadType ptINVALID = 128 Predefined value for invalid or uninitialized payload type variables.</p><h2>Detailed Description</h2>
<p>Payload types and formats.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
