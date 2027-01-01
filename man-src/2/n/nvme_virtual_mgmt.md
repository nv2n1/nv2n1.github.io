---
title: "nvme_virtual_mgmt(2)"
name: "nvme_virtual_mgmt"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_virtual_mgmt/"
description: "nvme_virtual_mgmt – Virtualization resource management"
---

<p>nvme_virtual_mgmt – Virtualization resource management</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_virtual_mgmt (struct nvme_virtual_mgmt_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_virtual_mgmt_args</i> argument structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The Virtualization Management command is supported by primary controllers that support the Virtualization Enhancements capability. This command is used for several functions:</p>
<p>- Modifying Flexible Resource allocation for the primary controller - Assigning Flexible Resources for secondary controllers - Setting the Online and Offline state for secondary controllers</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
