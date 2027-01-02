---
title: "RTCPCompoundHandler_SDESItem(3)"
name: "rtcpcompoundhandler_sdesitem"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcpcompoundhandler_sdesitem/"
description: "RTCPCompoundHandler::SDESItem – Struct for an item description of a SDES packet."
---

<p>RTCPCompoundHandler::SDESItem – Struct for an item description of a SDES packet.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rtcppkt.h&gt;</code></pre><h3>Public Attributes</h3><p>uint8 type item identifier. uint8 len item len in octets. char data [1] item content.</p><h2>Detailed Description</h2>
<p>Struct for an item description of a SDES packet.</p> <h2>Member Data Documentation</h2> <h3>char RTCPCompoundHandler::SDESItem::data[1]</h3>
<p>item content.</p> <h3>uint8 RTCPCompoundHandler::SDESItem::len</h3>
<p>item len in octets.</p> <h3>uint8 RTCPCompoundHandler::SDESItem::type</h3>
<p>item identifier.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
