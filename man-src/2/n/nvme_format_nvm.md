---
title: "nvme_format_nvm(2)"
name: "nvme_format_nvm"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_format_nvm/"
description: "nvme_format_nvm – Format nvme namespace(s)"
---

<p>nvme_format_nvm – Format nvme namespace(s)</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_format_nvm (struct nvme_format_nvm_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_format_nvme_args</i> argument structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The Format NVM command low level formats the NVM media. This command is used by the host to change the LBA data size and/or metadata size. A low level format may destroy all data and metadata associated with all namespaces or only the specific namespace associated with the command</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
