---
title: "nvme_id_ctrl_bpcap(2)"
name: "nvme_id_ctrl_bpcap"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_bpcap/"
description: "enum nvme_id_ctrl_bpcap – Boot Partition Capabilities"
---

<p>enum nvme_id_ctrl_bpcap – Boot Partition Capabilities</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_bpcap { NVME_CTRL_BACAP_RPMBBPWPS_SHIFT , NVME_CTRL_BACAP_SFBPWPS_SHIFT , NVME_CTRL_BACAP_RPMBBPWPS_MASK , NVME_CTRL_BACAP_SFBPWPS_MASK , NVME_CTRL_BACAP_RPMBBPWPS_NOT_SPECIFIED , NVME_CTRL_BACAP_RPMBBPWPS_NOT_SUPPORTED , NVME_CTRL_BACAP_RPMBBPWPS_SUPPORTED</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_BACAP_RPMBBPWPS_SHIFT</dt> 
<dd>Shift amount to get the RPMB Boot Partition Write Protection Support from the <i>struct</i> <i>nvme_id_ctrl</i>.bpcap field.</dd> 
<dt>NVME_CTRL_BACAP_SFBPWPS_SHIFT</dt> 
<dd>Shift amount to get the Set Features Boot Partition Write Protection Support from the <i>struct</i> <i>nvme_id_ctrl</i>.bpcap field.</dd> 
<dt>NVME_CTRL_BACAP_RPMBBPWPS_MASK</dt> 
<dd>Mask to get the RPMB Boot Partition Write Protection Support from the <i>struct</i> <i>nvme_id_ctrl</i>.bpcap field.</dd> 
<dt>NVME_CTRL_BACAP_SFBPWPS_MASK</dt> 
<dd>Mask to get the Set Features Boot Partition Write Protection Support from the <i>struct</i> <i>nvme_id_ctrl</i>.bpcap field.</dd> 
<dt>NVME_CTRL_BACAP_RPMBBPWPS_NOT_SPECIFIED</dt> 
<dd>Support for RPMB Boot Partition Write Protection is not specified.</dd> 
<dt>NVME_CTRL_BACAP_RPMBBPWPS_NOT_SUPPORTED</dt> 
<dd>RPMB Boot Partition Write Protection is not supported by this controller.</dd> 
<dt>NVME_CTRL_BACAP_RPMBBPWPS_SUPPORTED</dt> 
<dd>RPMB Boot Partition Write Protection is supported by this controller.</dd>
</dl>
