---
title: "nvme_cmd_format_mset(2)"
name: "nvme_cmd_format_mset"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_cmd_format_mset/"
description: "enum nvme_cmd_format_mset – Format NVM – Metadata Settings"
---

<p>enum nvme_cmd_format_mset – Format NVM - Metadata Settings</p> <h2>SYNOPSIS</h2>
<p>enum nvme_cmd_format_mset { NVME_FORMAT_MSET_SEPARATE , NVME_FORMAT_MSET_EXTENDED</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_FORMAT_MSET_SEPARATE</dt> 
<dd>indicates that the metadata is transferred as part of a separate buffer.</dd> 
<dt>NVME_FORMAT_MSET_EXTENDED</dt> 
<dd>indicates that the metadata is transferred as part of an extended data LBA.</dd>
</dl>
