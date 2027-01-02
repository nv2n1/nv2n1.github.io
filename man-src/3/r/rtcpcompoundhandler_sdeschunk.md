---
title: "RTCPCompoundHandler_SDESChunk(3)"
name: "rtcpcompoundhandler_sdeschunk"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcpcompoundhandler_sdeschunk/"
description: "RTCPCompoundHandler::SDESChunk – Struct for a chunk of items in a SDES RTCP packet."
---

<p>RTCPCompoundHandler::SDESChunk – Struct for a chunk of items in a SDES RTCP packet.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rtcppkt.h&gt;</code></pre><h3>Public Member Functions</h3><p>uint32 getSSRC () const</p><h3>Public Attributes</h3><p>uint32 ssrc SSRC identifer from sender. SDESItem item SDES item from sender.</p><h2>Detailed Description</h2>
<p>Struct for a chunk of items in a SDES RTCP packet.</p> <h2>Member Function Documentation</h2> <h3>uint32 RTCPCompoundHandler::SDESChunk::getSSRC () const [inline]</h3> <h2>Member Data Documentation</h2> <h3><b>SDESItem</b> RTCPCompoundHandler::SDESChunk::item</h3>
<p>SDES item from sender.</p> <h3>uint32 RTCPCompoundHandler::SDESChunk::ssrc</h3>
<p>SSRC identifer from sender.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
