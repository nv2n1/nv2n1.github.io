---
title: "payload(3)"
name: "payload"
section: "3"
letter: "p"
url: "/docs/linux/man/3-payload/"
description: "payload – Payload types and formats."
---

<p>payload – Payload types and formats.</p> <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>class PayloadFormat Base payload format class. class StaticPayloadFormat Static payload format objects. class DynamicPayloadFormat Dynamic payload format objects.</p><h3>Typedefs</h3><pre><code>typedef uint8 PayloadType
RTP payload type numeric identifier.</code></pre><h3>Enumerations</h3><p>enum StaticPayloadType { sptPCMU = 0, firstStaticPayloadType = sptPCMU, sptG726_32 = 2, sptGSM, sptG723, sptDVI4_8000, sptDVI4_16000, sptLPC, sptPCMA, sptG722, sptL16_DUAL, sptL16_MONO, sptQCELP, sptMPA = 14, sptG728, sptDVI4_11025, sptDVI4_22050, sptG729, lastStaticAudioPayloadType = sptG729, sptCELB = 25, sptJPEG, sptNV = 28, sptH261 = 31, sptMPV, sptMP2T, sptH263, lastStaticPayloadType = sptH263 } RTP static payload types (default bindings) defined in the AVP profile.</p><h3>Variables</h3><p>const PayloadType ptINVALID = 128 Predefined value for invalid or uninitialized payload type variables.</p> <h2>Typedef Documentation</h2> <h3>typedef uint8 <b>PayloadType</b></h3>
<p>RTP payload type numeric identifier. At the RTP level a payload format is identified with a 7 bit number. This number is binded to a payload format through non-RTP means (SIP, SAP, application specific rules, etc.)</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>StaticPayloadType</b></h3>
<p>RTP static payload types (default bindings) defined in the AVP profile.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>sptPCMU </i></b></dt> 
<dd>ITU-T G.711. mu-law audio 8 Khz (RFC 1890).</dd> 
<dt><b><i>firstStaticPayloadType </i></b></dt> 
 
<dt><b><i>sptG726_32 </i></b></dt> 
<dd>ITU-T G.726. ADPCM audio (RFC 1890).</dd> 
<dt><b><i>sptGSM </i></b></dt> 
<dd>GSM audio (RFC 1890).</dd> 
<dt><b><i>sptG723 </i></b></dt> 
<dd>ITU-T G.723. MP-MLQ ACELP audio (RFC 1890).</dd> 
<dt><b><i>sptDVI4_8000 </i></b></dt> 
<dd>Modified IMA ADPCM audio 8Khz (RFC 1890).</dd> 
<dt><b><i>sptDVI4_16000 </i></b></dt> 
<dd>Modified IMA ADPCM audio 16Khz (RFC 1890).</dd> 
<dt><b><i>sptLPC </i></b></dt> 
<dd>LPC audio (RFC 1890).</dd> 
<dt><b><i>sptPCMA </i></b></dt> 
<dd>ITU-T G.711 A-law audio 8 Khz (RFC 1890).</dd> 
<dt><b><i>sptG722 </i></b></dt> 
<dd>Audio (RFCs 1890, 3047).</dd> 
<dt><b><i>sptL16_DUAL </i></b></dt> 
<dd>Linear uncompressed dual audio (RFC 1890).</dd> 
<dt><b><i>sptL16_MONO </i></b></dt> 
<dd>Linear uncompressed mono audio (RFC 1890).</dd> 
<dt><b><i>sptQCELP </i></b></dt> 
<dd>Audio at 8000 hz.</dd> 
<dt><b><i>sptMPA </i></b></dt> 
<dd>MPEG Audio elem. stream (RFCs 1890, 2250).</dd> 
<dt><b><i>sptG728 </i></b></dt> 
<dd>ITU-T G.728. LD-CELP audio.</dd> 
<dt><b><i>sptDVI4_11025 </i></b></dt> 
<dd>DVI audio at 11025 hz (by Joseph Di Pol).</dd> 
<dt><b><i>sptDVI4_22050 </i></b></dt> 
<dd>DVI audio at 22050 hz (by Joseph Di Pol).</dd> 
<dt><b><i>sptG729 </i></b></dt> 
<dd>ITU-T G.729. CS-ACELP audio.</dd> 
<dt><b><i>lastStaticAudioPayloadType </i></b></dt> 
 
<dt><b><i>sptCELB </i></b></dt> 
<dd>Sun's propietary video (RFCs 1890, 2029).</dd> 
<dt><b><i>sptJPEG </i></b></dt> 
<dd>JPEG (ISO 10918) video (RFCs 1890, 2435).</dd> 
<dt><b><i>sptNV </i></b></dt> 
<dd>Ron Frederick's nv audio (RFC 1890).</dd> 
<dt><b><i>sptH261 </i></b></dt> 
<dd>ITU-T H.261 video (RFCs 1890, 2032).</dd> 
<dt><b><i>sptMPV </i></b></dt> 
<dd>MPEG Video elem. stream (RFCs 1890, 2250).</dd> 
<dt><b><i>sptMP2T </i></b></dt> 
<dd>MPEG 2 Transport stream (RFCs 1890, 2250).</dd> 
<dt><b><i>sptH263 </i></b></dt> 
<dd>ITU-T H.263 video (RFCs 2190, 2429).</dd> 
<dt><b><i>lastStaticPayloadType </i></b></dt> 

</dl> <h2>Variable Documentation</h2> <h3>const <b>PayloadType</b> ptINVALID = 128</h3>
<p>Predefined value for invalid or uninitialized payload type variables.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
