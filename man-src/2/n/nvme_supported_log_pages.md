---
title: "nvme_supported_log_pages(2)"
name: "nvme_supported_log_pages"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_supported_log_pages/"
description: "struct nvme_supported_log_pages – Supported Log Pages – Log"
---

<p>struct nvme_supported_log_pages – Supported Log Pages - Log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_supported_log_pages {
__le32 lid_support[NVME_LOG_SUPPORTED_LOG_PAGES_MAX];
};</code></pre><h2>Members</h2>
<dl> 
<dt>lid_support</dt> 
<dd>Log Page Identifier Supported</dd>
</dl> <h2>Description</h2>
<p>Supported Log Pages (Log Identifier 00h)</p>
