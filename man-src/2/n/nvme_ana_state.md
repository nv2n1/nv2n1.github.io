---
title: "nvme_ana_state(2)"
name: "nvme_ana_state"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ana_state/"
description: "enum nvme_ana_state – ANA Group Descriptor – Asymmetric Namespace Access State"
---

<p>enum nvme_ana_state – ANA Group Descriptor - Asymmetric Namespace Access State</p> <h2>SYNOPSIS</h2>
<p>enum nvme_ana_state { NVME_ANA_STATE_OPTIMIZED , NVME_ANA_STATE_NONOPTIMIZED , NVME_ANA_STATE_INACCESSIBLE , NVME_ANA_STATE_PERSISTENT_LOSS , NVME_ANA_STATE_CHANGE</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_ANA_STATE_OPTIMIZED</dt> 
<dd>ANA Optimized state</dd> 
<dt>NVME_ANA_STATE_NONOPTIMIZED</dt> 
<dd>ANA Non-Optimized state</dd> 
<dt>NVME_ANA_STATE_INACCESSIBLE</dt> 
<dd>ANA Inaccessible state</dd> 
<dt>NVME_ANA_STATE_PERSISTENT_LOSS</dt> 
<dd>ANA Persistent Loss state</dd> 
<dt>NVME_ANA_STATE_CHANGE</dt> 
<dd>ANA Change state</dd>
</dl>
