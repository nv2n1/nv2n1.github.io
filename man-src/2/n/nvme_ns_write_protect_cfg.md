---
title: "nvme_ns_write_protect_cfg(2)"
name: "nvme_ns_write_protect_cfg"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_write_protect_cfg/"
description: "enum nvme_ns_write_protect_cfg – Write Protection – Write Protection State"
---

<p>enum nvme_ns_write_protect_cfg – Write Protection - Write Protection State</p> <h2>SYNOPSIS</h2>
<p>enum nvme_ns_write_protect_cfg { NVME_NS_WP_CFG_NONE , NVME_NS_WP_CFG_PROTECT , NVME_NS_WP_CFG_PROTECT_POWER_CYCLE , NVME_NS_WP_CFG_PROTECT_PERMANENT</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_NS_WP_CFG_NONE</dt> 
<dd>No Write Protect</dd> 
<dt>NVME_NS_WP_CFG_PROTECT</dt> 
<dd>Write Protect</dd> 
<dt>NVME_NS_WP_CFG_PROTECT_POWER_CYCLE</dt> 
<dd>Write Protect Until Power Cycle</dd> 
<dt>NVME_NS_WP_CFG_PROTECT_PERMANENT</dt> 
<dd>Permanent Write Protect</dd>
</dl>
