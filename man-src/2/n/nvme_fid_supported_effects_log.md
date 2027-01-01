---
title: "nvme_fid_supported_effects_log(2)"
name: "nvme_fid_supported_effects_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fid_supported_effects_log/"
description: "struct nvme_fid_supported_effects_log – Feature Identifiers Supported and Effects"
---

<p>struct nvme_fid_supported_effects_log – Feature Identifiers Supported and Effects</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_fid_supported_effects_log {
__le32 fid_support[NVME_LOG_FID_SUPPORTED_EFFECTS_MAX];
};</code></pre><h2>Members</h2>
<dl> 
<dt>fid_support</dt> 
<dd>Feature Identifier Supported</dd>
</dl>
