---
title: "nvme_identify_uuid(2)"
name: "nvme_identify_uuid"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_uuid/"
description: "nvme_identify_uuid – Retrieves device's UUIDs"
---

<p>nvme_identify_uuid – Retrieves device's UUIDs</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_identify_uuid (int fd , struct nvme_id_uuid_list *uuid_list );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>uuid_list</dt> 
<dd>User space destination address to transfer the data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Each UUID List entry is either 0h, the NVMe Invalid UUID, or a valid UUID. Valid UUIDs are those which are non-zero and are not the NVMe Invalid UUID.</p>
<p>See <i>struct nvme_id_uuid_list</i> for the definition of the returned structure.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
