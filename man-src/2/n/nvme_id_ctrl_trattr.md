---
title: "nvme_id_ctrl_trattr(2)"
name: "nvme_id_ctrl_trattr"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_trattr/"
description: "enum nvme_id_ctrl_trattr – Tracking Attributes"
---

<p>enum nvme_id_ctrl_trattr – Tracking Attributes</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_trattr { NVME_CTRL_TRATTR_THMCS_SHIFT , NVME_CTRL_TRATTR_TUDCS_SHIFT , NVME_CTRL_TRATTR_MRTLL_SHIFT , NVME_CTRL_TRATTR_THMCS_MASK , NVME_CTRL_TRATTR_TUDCS_MASK , NVME_CTRL_TRATTR_MRTLL_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_TRATTR_THMCS_SHIFT</dt> 
<dd>Shift amount to get the Track Host Memory Changes Support from the <i>struct nvme_id_ctrl</i>.trattr field.</dd> 
<dt>NVME_CTRL_TRATTR_TUDCS_SHIFT</dt> 
<dd>Shift amount to get the Track User Data Changes Support from the <i>struct nvme_id_ctrl</i>.trattr field.</dd> 
<dt>NVME_CTRL_TRATTR_MRTLL_SHIFT</dt> 
<dd>Shift amount to get the Memory Range Tracking Length Limit from the <i>struct nvme_id_ctrl</i>.trattr field.</dd> 
<dt>NVME_CTRL_TRATTR_THMCS_MASK</dt> 
<dd>Mask to get the Track Host Memory Changes Support from the <i>struct nvme_id_ctrl</i>.trattr field.</dd> 
<dt>NVME_CTRL_TRATTR_TUDCS_MASK</dt> 
<dd>Mask to get the Track User Data Changes Support from the <i>struct nvme_id_ctrl</i>.trattr field.</dd> 
<dt>NVME_CTRL_TRATTR_MRTLL_MASK</dt> 
<dd>Mask to get the Memory Range Tracking Length Limit from the <i>struct nvme_id_ctrl</i>.trattr field.</dd>
</dl>
