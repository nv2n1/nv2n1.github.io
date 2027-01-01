---
title: "nvme_fw_commit(2)"
name: "nvme_fw_commit"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fw_commit/"
description: "nvme_fw_commit – Commit firmware using the specified action"
---

<p>nvme_fw_commit – Commit firmware using the specified action</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_fw_commit (struct nvme_fw_commit_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_fw_commit_args</i> argument structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The Firmware Commit command modifies the firmware image or Boot Partitions.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise. The command status response may specify additional reset actions required to complete the commit process.</p>
