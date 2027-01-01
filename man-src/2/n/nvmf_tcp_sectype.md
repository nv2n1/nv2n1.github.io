---
title: "nvmf_tcp_sectype(2)"
name: "nvmf_tcp_sectype"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_tcp_sectype/"
description: "enum nvmf_tcp_sectype – Transport Specific Address Subtype Definition for NVMe/TCP Transport"
---

<p>enum nvmf_tcp_sectype – Transport Specific Address Subtype Definition for NVMe/TCP Transport</p> <h2>SYNOPSIS</h2>
<p>enum nvmf_tcp_sectype { NVMF_TCP_SECTYPE_NONE , NVMF_TCP_SECTYPE_TLS , NVMF_TCP_SECTYPE_TLS13</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVMF_TCP_SECTYPE_NONE</dt> 
<dd>No Security</dd> 
<dt>NVMF_TCP_SECTYPE_TLS</dt> 
<dd>Transport Layer Security version 1.2</dd> 
<dt>NVMF_TCP_SECTYPE_TLS13</dt> 
<dd>Transport Layer Security version 1.3 or a subsequent version. The TLS protocol negotiates the version and cipher suite for each TCP connection.</dd>
</dl>
