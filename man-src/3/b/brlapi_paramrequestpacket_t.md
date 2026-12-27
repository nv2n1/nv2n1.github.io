---
title: "brlapi_paramRequestPacket_t(3)"
name: "brlapi_paramrequestpacket_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi_paramrequestpacket_t/"
description: "brlapi_paramRequestPacket_t"
---

<p>brlapi_paramRequestPacket_t</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;brlapi_protocol.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t flags brlapi_param_t param uint32_t subparam_hi uint32_t subparam_lo</p><h2>Detailed Description</h2>
<p>Structure of Parameter request</p> <h2>Field Documentation</h2> <h3>uint32_t brlapi_paramRequestPacket_t::flags</h3> <h3><b>brlapi_param_t</b> brlapi_paramRequestPacket_t::param</h3>
<p>Flags to tell whether/how to get values</p> <h3>uint32_t brlapi_paramRequestPacket_t::subparam_hi</h3>
<p>Which parameter to be transmitted</p> <h3>uint32_t brlapi_paramRequestPacket_t::subparam_lo</h3>
<p>Which sub-parameter being transmitted, hi 32bits</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>
