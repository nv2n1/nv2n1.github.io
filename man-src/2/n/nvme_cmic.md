---
title: "nvme_cmic(2)"
name: "nvme_cmic"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_cmic/"
description: "enum nvme_cmic – This field indicates the controller multi-path I/O and NS sharing capabilities"
---

<p>enum nvme_cmic – This field indicates the controller multi-path I/O and NS sharing capabilities</p> <h2>SYNOPSIS</h2>
<p>enum nvme_cmic { NVME_CMIC_MULTI_PORT_SHIFT , NVME_CMIC_MULTI_CTRL_SHIFT , NVME_CMIC_MULTI_SRIOV_SHIFT , NVME_CMIC_MULTI_ANA_SHIFT , NVME_CMIC_MULTI_RSVD_SHIFT , NVME_CMIC_MULTI_PORT_MASK , NVME_CMIC_MULTI_CTRL_MASK , NVME_CMIC_MULTI_SRIOV_MASK , NVME_CMIC_MULTI_ANA_MASK , NVME_CMIC_MULTI_RSVD_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CMIC_MULTI_PORT_SHIFT</dt> 
<dd>Shift amount to get the NVM subsystem port</dd> 
<dt>NVME_CMIC_MULTI_CTRL_SHIFT</dt> 
<dd>Shift amount to get the controllers</dd> 
<dt>NVME_CMIC_MULTI_SRIOV_SHIFT</dt> 
<dd>Shift amount to get the SR-IOV virtual function</dd> 
<dt>NVME_CMIC_MULTI_ANA_SHIFT</dt> 
<dd>Shift amount to get the asymmetric namespace access reporting</dd> 
<dt>NVME_CMIC_MULTI_RSVD_SHIFT</dt> 
<dd>Shift amount to get the reserved</dd> 
<dt>NVME_CMIC_MULTI_PORT_MASK</dt> 
<dd>Mask to get the NVM subsystem port</dd> 
<dt>NVME_CMIC_MULTI_CTRL_MASK</dt> 
<dd>Mask to get the controllers</dd> 
<dt>NVME_CMIC_MULTI_SRIOV_MASK</dt> 
<dd>Mask to get the SR-IOV virtual function</dd> 
<dt>NVME_CMIC_MULTI_ANA_MASK</dt> 
<dd>Mask to get the asymmetric namespace access reporting</dd> 
<dt>NVME_CMIC_MULTI_RSVD_MASK</dt> 
<dd>Mask to get the reserved</dd>
</dl>
