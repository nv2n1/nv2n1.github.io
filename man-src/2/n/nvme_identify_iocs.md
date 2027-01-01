---
title: "nvme_identify_iocs(2)"
name: "nvme_identify_iocs"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_iocs/"
description: "nvme_identify_iocs – I/O command set data structure"
---

<p>nvme_identify_iocs – I/O command set data structure</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_identify_iocs (int fd , __u16 cntlid , struct nvme_id_iocs *iocs );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>cntlid</dt> 
<dd>Controller ID</dd> 
<dt>iocs</dt> 
<dd>User space destination address to transfer the data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieves list of the controller's supported io command set vectors. See <i>struct nvme_id_iocs</i>.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
