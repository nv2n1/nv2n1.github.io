---
title: "brlapi_paramValuePacket_t(3)"
name: "brlapi_paramvaluepacket_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi_paramvaluepacket_t/"
description: "brlapi_paramValuePacket_t"
---

<p>brlapi_paramValuePacket_t</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;brlapi_protocol.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t flags brlapi_param_t param uint32_t subparam_hi uint32_t subparam_lo unsigned char data [BRLAPI_MAXPARAMSIZE]</p><h2>Detailed Description</h2>
<p>Structure of Parameter value or update</p> <h2>Field Documentation</h2> <h3>unsigned char brlapi_paramValuePacket_t::data[<b>BRLAPI_MAXPARAMSIZE</b>]</h3>
<p>Which sub-parameter being transmitted, lo 32bits</p> <h3>uint32_t brlapi_paramValuePacket_t::flags</h3> <h3><b>brlapi_param_t</b> brlapi_paramValuePacket_t::param</h3>
<p>Flags to tell how value was gotten</p> <h3>uint32_t brlapi_paramValuePacket_t::subparam_hi</h3>
<p>Which parameter being transmitted</p> <h3>uint32_t brlapi_paramValuePacket_t::subparam_lo</h3>
<p>Which sub-parameter being transmitted, hi 32bits</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>
