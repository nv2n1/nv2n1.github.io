---
title: "nvmf_trtype(2)"
name: "nvmf_trtype"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_trtype/"
description: "enum nvmf_trtype – Transport Type codes for Discovery Log Page entry TRTYPE field"
---

<p>enum nvmf_trtype – Transport Type codes for Discovery Log Page entry TRTYPE field</p> <h2>SYNOPSIS</h2>
<p>enum nvmf_trtype { NVMF_TRTYPE_UNSPECIFIED , NVMF_TRTYPE_RDMA , NVMF_TRTYPE_FC , NVMF_TRTYPE_TCP , NVMF_TRTYPE_LOOP , NVMF_TRTYPE_MAX</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVMF_TRTYPE_UNSPECIFIED</dt> 
<dd>Not indicated</dd> 
<dt>NVMF_TRTYPE_RDMA</dt> 
<dd>RDMA</dd> 
<dt>NVMF_TRTYPE_FC</dt> 
<dd>Fibre Channel</dd> 
<dt>NVMF_TRTYPE_TCP</dt> 
<dd>TCP</dd> 
<dt>NVMF_TRTYPE_LOOP</dt> 
<dd>Intra-host Transport (i.e., loopback), reserved for host usage.</dd> 
<dt>NVMF_TRTYPE_MAX</dt> 
<dd>Maximum value for <i>enum nvmf_trtype</i></dd>
</dl>
