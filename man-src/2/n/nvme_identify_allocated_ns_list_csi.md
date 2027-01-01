---
title: "nvme_identify_allocated_ns_list_csi(2)"
name: "nvme_identify_allocated_ns_list_csi"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_allocated_ns_list_csi/"
description: "nvme_identify_allocated_ns_list_csi – Allocated namespace ID list associated with a specified I/O command set"
---

<p>nvme_identify_allocated_ns_list_csi – Allocated namespace ID list associated with a specified I/O command set</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_identify_allocated_ns_list_csi (int fd , __u32 nsid , enum nvme_csi csi , struct nvme_ns_list *ns_list );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Return namespaces greater than this identifier</dd> 
<dt>csi</dt> 
<dd>Command Set Identifier</dd> 
<dt>ns_list</dt> 
<dd>User space destination address to transfer the data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>A list of 1024 namespace IDs is returned to the host containing allocated NSIDs in increasing order that are greater than the value specified in the <i>nsid</i> field of the command and matching the I/O Command Set specified in the <i>csi</i> argument.</p>
<p>See <i>struct nvme_ns_list</i> for the definition of the returned structure.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
