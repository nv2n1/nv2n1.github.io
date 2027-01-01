---
title: "nvme_id_ctrl_lpa(2)"
name: "nvme_id_ctrl_lpa"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_lpa/"
description: "enum nvme_id_ctrl_lpa – Flags indicating optional attributes for log pages that are accessed via the Get Log Page command."
---

<p>enum nvme_id_ctrl_lpa – Flags indicating optional attributes for log pages that are accessed via the Get Log Page command.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_lpa { NVME_CTRL_LPA_SMART_PER_NS , NVME_CTRL_LPA_CMD_EFFECTS , NVME_CTRL_LPA_EXTENDED , NVME_CTRL_LPA_TELEMETRY , NVME_CTRL_LPA_PERSETENT_EVENT , NVME_CTRL_LPA_LI0_LI5_LI12_LI13 , NVME_CTRL_LPA_DA4_TELEMETRY</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_LPA_SMART_PER_NS</dt> 
<dd>If set, controller supports SMART/Health log page on a per namespace basis.</dd> 
<dt>NVME_CTRL_LPA_CMD_EFFECTS</dt> 
<dd>If Set, the controller supports the commands supported and effects log page.</dd> 
<dt>NVME_CTRL_LPA_EXTENDED</dt> 
<dd>If set, the controller supports extended data for log page command including extended number of dwords and log page offset fields.</dd> 
<dt>NVME_CTRL_LPA_TELEMETRY</dt> 
<dd>If set, the controller supports the telemetry host-initiated and telemetry controller-initiated log pages and sending telemetry log notices.</dd> 
<dt>NVME_CTRL_LPA_PERSETENT_EVENT</dt> 
<dd>If set, the controller supports persistent event log.</dd> 
<dt>NVME_CTRL_LPA_LI0_LI5_LI12_LI13</dt> 
<dd>If set, the controller supports - log pages log page. - returning scope of each command in commands supported and effects log page. - feature identifiers supported and effects log page. - NVMe-MI commands supported and effects log page.</dd> 
<dt>NVME_CTRL_LPA_DA4_TELEMETRY</dt> 
<dd>If set, the controller supports data area 4 for telemetry host-initiated and telemetry.</dd>
</dl>
