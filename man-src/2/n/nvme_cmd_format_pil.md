---
title: "nvme_cmd_format_pil(2)"
name: "nvme_cmd_format_pil"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_cmd_format_pil/"
description: "enum nvme_cmd_format_pil – Format NVM – Protection Information Location"
---

<p>enum nvme_cmd_format_pil – Format NVM - Protection Information Location</p> <h2>SYNOPSIS</h2>
<p>enum nvme_cmd_format_pil { NVME_FORMAT_PIL_LAST , NVME_FORMAT_PIL_FIRST</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_FORMAT_PIL_LAST</dt> 
<dd>Protection information is transferred as the last bytes of metadata.</dd> 
<dt>NVME_FORMAT_PIL_FIRST</dt> 
<dd>Protection information is transferred as the first bytes of metadata.</dd>
</dl>
