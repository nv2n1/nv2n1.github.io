---
title: "nvme_identify_nvmset_list(2)"
name: "nvme_identify_nvmset_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_nvmset_list/"
description: "nvme_identify_nvmset_list – Retrieves NVM Set List"
---

<p>nvme_identify_nvmset_list – Retrieves NVM Set List</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_identify_nvmset_list (int fd , __u16 nvmsetid , struct nvme_id_nvmset_list *nvmset );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nvmsetid</dt> 
<dd>NVM Set Identifier</dd> 
<dt>nvmset</dt> 
<dd>User space destination address to transfer the data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieves an NVM Set List, <i>struct nvme_id_nvmset_list</i>. The data structure is an ordered list by NVM Set Identifier, starting with the first NVM Set Identifier supported by the NVM subsystem that is equal to or greater than the NVM Set Identifier.</p>
<p>See <i>struct nvme_id_nvmset_list</i> for the definition of the returned structure.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
