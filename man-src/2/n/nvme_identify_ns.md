---
title: "nvme_identify_ns(2)"
name: "nvme_identify_ns"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_ns/"
description: "nvme_identify_ns – Retrieves nvme identify namespace"
---

<p>nvme_identify_ns – Retrieves nvme identify namespace</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_identify_ns (int fd , __u32 nsid , struct nvme_id_ns *ns );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace to identify</dd> 
<dt>ns</dt> 
<dd>User space destination address to transfer the data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If the Namespace Identifier (NSID) field specifies an active NSID, then the Identify Namespace data structure is returned to the host for that specified namespace.</p>
<p>If the controller supports the Namespace Management capability and the NSID field is set to NVME_NSID_ALL, then the controller returns an Identify Namespace data structure that specifies capabilities that are common across namespaces for this controller.</p>
<p>See <i>struct nvme_id_ns</i> for details on the structure returned.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
