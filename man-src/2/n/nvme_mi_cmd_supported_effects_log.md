---
title: "nvme_mi_cmd_supported_effects_log(2)"
name: "nvme_mi_cmd_supported_effects_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_cmd_supported_effects_log/"
description: "struct nvme_mi_cmd_supported_effects_log – NVMe-MI Commands Supported and Effects Log"
---

<p>struct nvme_mi_cmd_supported_effects_log – NVMe-MI Commands Supported and Effects Log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_cmd_supported_effects_log {
__le32 mi_cmd_support[NVME_LOG_MI_CMD_SUPPORTED_EFFECTS_MAX];
__le32 reserved1[NVME_LOG_MI_CMD_SUPPORTED_EFFECTS_RESERVED];
};</code></pre><h2>Members</h2>
<dl> 
<dt>mi_cmd_support</dt> 
<dd>NVMe-MI Commands Supported</dd> 
<dt>reserved1</dt> 
<dd>Reserved</dd>
</dl>
