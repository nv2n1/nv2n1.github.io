---
title: "nvme_nvm_identify_ctrl(2)"
name: "nvme_nvm_identify_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_nvm_identify_ctrl/"
description: "nvme_nvm_identify_ctrl – Identify controller data"
---

<p>nvme_nvm_identify_ctrl – Identify controller data</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_nvm_identify_ctrl (int fd , struct nvme_id_ctrl_nvm *id );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>id</dt> 
<dd>User space destination address to transfer the data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Return an identify controller data structure to the host of processing controller.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
