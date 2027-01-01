---
title: "nbft_ssns_trflags(2)"
name: "nbft_ssns_trflags"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nbft_ssns_trflags/"
description: "enum nbft_ssns_trflags – SSNS Transport Specific Flags Field (Figure 17)"
---

<p>enum nbft_ssns_trflags – SSNS Transport Specific Flags Field (Figure 17)</p> <h2>SYNOPSIS</h2>
<p>enum nbft_ssns_trflags { NBFT_SSNS_TRFLAG_VALID , NBFT_SSNS_PDU_HEADER_DIGEST , NBFT_SSNS_DATA_DIGEST</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NBFT_SSNS_TRFLAG_VALID</dt> 
<dd>Transport Specific Flags in Use: If set to 1h, then this descriptor is valid. If cleared to 0h, then this descriptor is not valid.</dd> 
<dt>NBFT_SSNS_PDU_HEADER_DIGEST</dt> 
<dd>PDU Header Digest (HDGST) Flag: If set to 1h, then the host or administrator required the connection described by this Subsystem and Namespace Descriptor to use the NVM Header Digest Enabled. A consumer of this information should attempt to use NVM Header Digest when recreating this connection if enabled. If cleared to 0h, then the host or administrator did not require the connection described by this Subsystem and Namespace Descriptor to use the NVM Header Digest Enabled.</dd> 
<dt>NBFT_SSNS_DATA_DIGEST</dt> 
<dd>Data Digest (DDGST) Flag: If set to 1h, then the host or administrator required the connection described by this Subsystem and Namespace Descriptor to use the NVM Data Digest Enabled. If cleared to 0h, then the host or administrator did not require the connection described by this Subsystem and Namespace Descriptor to use the NVM Data Digest Enabled. A consumer of this field should attempt to use NVM Data Digest when recreating this connection if enabled.</dd>
</dl>
