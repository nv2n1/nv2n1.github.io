---
title: "nvme_id_ctrl_anacap(2)"
name: "nvme_id_ctrl_anacap"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_anacap/"
description: "enum nvme_id_ctrl_anacap – This field indicates the capabilities associated with Asymmetric Namespace Access Reporting."
---

<p>enum nvme_id_ctrl_anacap – This field indicates the capabilities associated with Asymmetric Namespace Access Reporting.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_anacap { NVME_CTRL_ANACAP_OPT , NVME_CTRL_ANACAP_NON_OPT , NVME_CTRL_ANACAP_INACCESSIBLE , NVME_CTRL_ANACAP_PERSISTENT_LOSS , NVME_CTRL_ANACAP_CHANGE , NVME_CTRL_ANACAP_GRPID_NO_CHG , NVME_CTRL_ANACAP_GRPID_MGMT</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_ANACAP_OPT</dt> 
<dd>If set, then the controller is able to report ANA Optimized state.</dd> 
<dt>NVME_CTRL_ANACAP_NON_OPT</dt> 
<dd>If set, then the controller is able to report ANA Non-Optimized state.</dd> 
<dt>NVME_CTRL_ANACAP_INACCESSIBLE</dt> 
<dd>If set, then the controller is able to report ANA Inaccessible state.</dd> 
<dt>NVME_CTRL_ANACAP_PERSISTENT_LOSS</dt> 
<dd>If set, then the controller is able to report ANA Persistent Loss state.</dd> 
<dt>NVME_CTRL_ANACAP_CHANGE</dt> 
<dd>If set, then the controller is able to report ANA Change state.</dd> 
<dt>NVME_CTRL_ANACAP_GRPID_NO_CHG</dt> 
<dd>If set, then the ANAGRPID field in the Identify Namespace data structure (<i>struct nvme_id_ns</i>.anagrpid), does not change while the namespace is attached to any controller.</dd> 
<dt>NVME_CTRL_ANACAP_GRPID_MGMT</dt> 
<dd>If set, then the controller supports a non-zero value in the ANAGRPID field of the Namespace Management command.</dd>
</dl>
