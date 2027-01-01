---
title: "nvme_get_lba_status(2)"
name: "nvme_get_lba_status"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_lba_status/"
description: "nvme_get_lba_status – Retrieve information on possibly unrecoverable LBAs"
---

<p>nvme_get_lba_status – Retrieve information on possibly unrecoverable LBAs</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_lba_status (struct nvme_get_lba_status_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_get_lba_status_args</i> argument structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The Get LBA Status command requests information about Potentially Unrecoverable LBAs. Refer to the specification for action type descriptions.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
