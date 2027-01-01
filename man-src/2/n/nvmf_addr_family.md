---
title: "nvmf_addr_family(2)"
name: "nvmf_addr_family"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_addr_family/"
description: "enum nvmf_addr_family – Address Family codes for Discovery Log Page entry ADRFAM field"
---

<p>enum nvmf_addr_family – Address Family codes for Discovery Log Page entry ADRFAM field</p> <h2>SYNOPSIS</h2>
<p>enum nvmf_addr_family { NVMF_ADDR_FAMILY_PCI , NVMF_ADDR_FAMILY_IP4 , NVMF_ADDR_FAMILY_IP6 , NVMF_ADDR_FAMILY_IB , NVMF_ADDR_FAMILY_FC , NVMF_ADDR_FAMILY_LOOP</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVMF_ADDR_FAMILY_PCI</dt> 
<dd>PCIe</dd> 
<dt>NVMF_ADDR_FAMILY_IP4</dt> 
<dd>AF_INET: IPv4 address family.</dd> 
<dt>NVMF_ADDR_FAMILY_IP6</dt> 
<dd>AF_INET6: IPv6 address family.</dd> 
<dt>NVMF_ADDR_FAMILY_IB</dt> 
<dd>AF_IB: InfiniBand address family.</dd> 
<dt>NVMF_ADDR_FAMILY_FC</dt> 
<dd>Fibre Channel address family.</dd> 
<dt>NVMF_ADDR_FAMILY_LOOP</dt> 
<dd>Intra-host Transport (i.e., loopback), reserved for host usage.</dd>
</dl>
