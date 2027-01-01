---
title: "nvme_zns_zs(2)"
name: "nvme_zns_zs"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_zns_zs/"
description: "enum nvme_zns_zs – Zone Descriptor Data Structure – Zone State"
---

<p>enum nvme_zns_zs – Zone Descriptor Data Structure - Zone State</p> <h2>SYNOPSIS</h2>
<p>enum nvme_zns_zs { NVME_ZNS_ZS_EMPTY , NVME_ZNS_ZS_IMPL_OPEN , NVME_ZNS_ZS_EXPL_OPEN , NVME_ZNS_ZS_CLOSED , NVME_ZNS_ZS_READ_ONLY , NVME_ZNS_ZS_FULL , NVME_ZNS_ZS_OFFLINE</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_ZNS_ZS_EMPTY</dt> 
<dd>Empty state</dd> 
<dt>NVME_ZNS_ZS_IMPL_OPEN</dt> 
<dd>Implicitly open state</dd> 
<dt>NVME_ZNS_ZS_EXPL_OPEN</dt> 
<dd>Explicitly open state</dd> 
<dt>NVME_ZNS_ZS_CLOSED</dt> 
<dd>Closed state</dd> 
<dt>NVME_ZNS_ZS_READ_ONLY</dt> 
<dd>Read only state</dd> 
<dt>NVME_ZNS_ZS_FULL</dt> 
<dd>Full state</dd> 
<dt>NVME_ZNS_ZS_OFFLINE</dt> 
<dd>Offline state</dd>
</dl>
