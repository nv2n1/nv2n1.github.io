---
title: "nvme_cmd_effects_log(2)"
name: "nvme_cmd_effects_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_cmd_effects_log/"
description: "struct nvme_cmd_effects_log – Commands Supported and Effects Log"
---

<p>struct nvme_cmd_effects_log – Commands Supported and Effects Log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_cmd_effects_log {
__le32 acs[256];
__le32 iocs[256];
__u8 rsvd[2048];
};</code></pre><h2>Members</h2>
<dl> 
<dt>acs</dt> 
<dd>Admin Command Supported</dd> 
<dt>iocs</dt> 
<dd>I/O Command Supported</dd> 
<dt>rsvd</dt> 
<dd>Reserved</dd>
</dl>
