---
title: "nvme_sanitize_start_event(2)"
name: "nvme_sanitize_start_event"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_sanitize_start_event/"
description: "struct nvme_sanitize_start_event – Sanitize Start Event Data"
---

<p>struct nvme_sanitize_start_event – Sanitize Start Event Data</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_sanitize_start_event {
__le32 sani_cap;
__le32 sani_cdw10;
__le32 sani_cdw11;
};</code></pre><h2>Members</h2>
<dl> 
<dt>sani_cap</dt> 
<dd>SANICAP</dd> 
<dt>sani_cdw10</dt> 
<dd>Sanitize CDW10</dd> 
<dt>sani_cdw11</dt> 
<dd>Sanitize CDW11</dd>
</dl>
