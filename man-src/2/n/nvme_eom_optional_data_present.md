---
title: "nvme_eom_optional_data_present(2)"
name: "nvme_eom_optional_data_present"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_eom_optional_data_present/"
description: "enum nvme_eom_optional_data_present – EOM Optional Data Present Fields"
---

<p>enum nvme_eom_optional_data_present – EOM Optional Data Present Fields</p> <h2>SYNOPSIS</h2>
<p>enum nvme_eom_optional_data_present { NVME_EOM_ODP_PEFP_SHIFT , NVME_EOM_ODP_EDFP_SHIFT , NVME_EOM_ODP_RSVD_SHIFT , NVME_EOM_ODP_PEFP_MASK , NVME_EOM_ODP_EDFP_MASK , NVME_EOM_ODP_RSVD_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_EOM_ODP_PEFP_SHIFT</dt> 
<dd>Shift amount to get the printable eye field present from the <i>struct nvme_phy_rx_eom_log</i>.odp field.</dd> 
<dt>NVME_EOM_ODP_EDFP_SHIFT</dt> 
<dd>Shift amount to get the eye data field present from the <i>struct nvme_phy_rx_eom_log</i>.odp field.</dd> 
<dt>NVME_EOM_ODP_RSVD_SHIFT</dt> 
<dd>Shift amount to get the reserved optional data present from the <i>struct nvme_phy_rx_eom_log</i>.odp field.</dd> 
<dt>NVME_EOM_ODP_PEFP_MASK</dt> 
<dd>Mask to get the printable eye field present from the <i>struct nvme_phy_rx_eom_log</i>.odp field.</dd> 
<dt>NVME_EOM_ODP_EDFP_MASK</dt> 
<dd>Mask to get the eye data field present from the <i>struct nvme_phy_rx_eom_log</i>.odp field.</dd> 
<dt>NVME_EOM_ODP_RSVD_MASK</dt> 
<dd>Mask to get the reserved data present from the <i>struct nvme_phy_rx_eom_log</i>.odp field.</dd>
</dl>
