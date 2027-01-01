---
title: "nvme_set_property(2)"
name: "nvme_set_property"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_property/"
description: "nvme_set_property – Set controller property"
---

<p>nvme_set_property – Set controller property</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_set_property (struct nvme_set_property_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_set_property_args</i> argument structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This is an NVMe-over-Fabrics specific command, not applicable to PCIe. These properties align to the PCI MMIO controller registers.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
