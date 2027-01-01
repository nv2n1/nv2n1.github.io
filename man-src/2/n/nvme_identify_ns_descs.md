---
title: "nvme_identify_ns_descs(2)"
name: "nvme_identify_ns_descs"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_ns_descs/"
description: "nvme_identify_ns_descs – Retrieves namespace descriptor list"
---

<p>nvme_identify_ns_descs – Retrieves namespace descriptor list</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_identify_ns_descs (int fd , __u32 nsid , struct nvme_ns_id_desc *descs );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>The namespace id to retrieve descriptors</dd> 
<dt>descs</dt> 
<dd>User space destination address to transfer the data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>A list of Namespace Identification Descriptor structures is returned to the host for the namespace specified in the Namespace Identifier (NSID) field if it is an active NSID.</p>
<p>The data returned is in the form of an array of 'struct nvme_ns_id_desc'.</p>
<p>See <i>struct nvme_ns_id_desc</i> for the definition of the returned structure.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
