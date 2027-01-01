---
title: "nvme_feat_nswpcfg_state(2)"
name: "nvme_feat_nswpcfg_state"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_feat_nswpcfg_state/"
description: "enum nvme_feat_nswpcfg_state – Write Protection – Write Protection State"
---

<p>enum nvme_feat_nswpcfg_state – Write Protection - Write Protection State</p> <h2>SYNOPSIS</h2>
<p>enum nvme_feat_nswpcfg_state { NVME_FEAT_NS_NO_WRITE_PROTECT , NVME_FEAT_NS_WRITE_PROTECT , NVME_FEAT_NS_WRITE_PROTECT_PWR_CYCLE , NVME_FEAT_NS_WRITE_PROTECT_PERMANENT</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_FEAT_NS_NO_WRITE_PROTECT</dt> 
<dd>No Write Protect</dd> 
<dt>NVME_FEAT_NS_WRITE_PROTECT</dt> 
<dd>Write Protect</dd> 
<dt>NVME_FEAT_NS_WRITE_PROTECT_PWR_CYCLE</dt> 
<dd>Write Protect Until Power Cycle</dd> 
<dt>NVME_FEAT_NS_WRITE_PROTECT_PERMANENT</dt> 
<dd>Permanent Write Protect</dd>
</dl>
