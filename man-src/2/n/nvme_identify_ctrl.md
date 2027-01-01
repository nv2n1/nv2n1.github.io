---
title: "nvme_identify_ctrl(2)"
name: "nvme_identify_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_ctrl/"
description: "nvme_identify_ctrl – Retrieves nvme identify controller"
---

<p>nvme_identify_ctrl – Retrieves nvme identify controller</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_identify_ctrl (int fd , struct nvme_id_ctrl *id );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>id</dt> 
<dd>User space destination address to transfer the data,</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sends nvme identify with CNS value NVME_IDENTIFY_CNS_CTRL.</p>
<p>See <i>struct nvme_id_ctrl</i> for details on the data returned.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
