---
title: "nvme_mi_mi_read_mi_data_ctrl_list(2)"
name: "nvme_mi_mi_read_mi_data_ctrl_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_mi_read_mi_data_ctrl_list/"
description: "nvme_mi_mi_read_mi_data_ctrl_list – Perform a Read MI Data Structure command, retrieving the list of attached controllers."
---

<p>nvme_mi_mi_read_mi_data_ctrl_list – Perform a Read MI Data Structure command, retrieving the list of attached controllers.</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_mi_read_mi_data_ctrl_list (nvme_mi_ep_t ep , __u8 start_ctrlid , struct nvme_ctrl_list *list );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ep</dt> 
<dd>endpoint for MI communication</dd> 
<dt>start_ctrlid</dt> 
<dd>starting controller ID</dd> 
<dt>list</dt> 
<dd>controller list to populate</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieves the list of attached controllers, with IDs greater than or equal to <i>start_ctrlid</i>.</p>
<p>See <i>struct nvme_ctrl_list</i>.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise..</p>
