---
title: "nvme_identify_domain_list(2)"
name: "nvme_identify_domain_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_domain_list/"
description: "nvme_identify_domain_list – Domain list data"
---

<p>nvme_identify_domain_list – Domain list data</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_identify_domain_list (int fd , __u16 domid , struct nvme_id_domain_list *list );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>domid</dt> 
<dd>Domain ID</dd> 
<dt>list</dt> 
<dd>User space destination address to transfer data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>A list of 31 domain IDs is returned to the host containing domain attributes in increasing order that are greater than the value specified in the <i>domid</i> field.</p>
<p>See <i>struct nvme_identify_domain_attr</i> for the definition of the returned structure.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
