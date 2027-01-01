---
title: "nvme_mi_admin_fw_commit(2)"
name: "nvme_mi_admin_fw_commit"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_fw_commit/"
description: "nvme_mi_admin_fw_commit – Commit firmware using the specified action"
---

<p>nvme_mi_admin_fw_commit – Commit firmware using the specified action</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_fw_commit (nvme_mi_ctrl_t ctrl , struct nvme_fw_commit_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to send firmware data to</dd> 
<dt>args</dt> 
<dd><i>struct nvme_fw_download_args</i> argument structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The Firmware Commit command modifies the firmware image or Boot Partitions.</p> <h2>RETURN</h2>
<p>0 on success, non-zero on failure</p>
