---
title: "nvme_mi_admin_format_nvm(2)"
name: "nvme_mi_admin_format_nvm"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_format_nvm/"
description: "nvme_mi_admin_format_nvm – Format NVMe namespace"
---

<p>nvme_mi_admin_format_nvm – Format NVMe namespace</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_format_nvm (nvme_mi_ctrl_t ctrl , struct nvme_format_nvm_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to send command to</dd> 
<dt>args</dt> 
<dd>Format NVM command arguments</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Perform a low-level format to set the LBA data &amp; metadata size. May destroy data &amp; metadata on the specified namespaces</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
