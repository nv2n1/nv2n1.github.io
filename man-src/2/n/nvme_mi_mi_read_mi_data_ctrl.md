---
title: "nvme_mi_mi_read_mi_data_ctrl(2)"
name: "nvme_mi_mi_read_mi_data_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_mi_read_mi_data_ctrl/"
description: "nvme_mi_mi_read_mi_data_ctrl – Perform a Read MI Data Structure command, retrieving controller information"
---

<p>nvme_mi_mi_read_mi_data_ctrl – Perform a Read MI Data Structure command, retrieving controller information</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_mi_read_mi_data_ctrl (nvme_mi_ep_t ep , __u16 ctrl_id , struct nvme_mi_read_ctrl_info *ctrl );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ep</dt> 
<dd>endpoint for MI communication</dd> 
<dt>ctrl_id</dt> 
<dd>ID of controller to query</dd> 
<dt>ctrl</dt> 
<dd>controller data to populate</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieves the Controller Information Data Structure for the attached controller with ID <i>ctrlid</i>.</p>
<p>See <i>struct nvme_mi_read_ctrl_info</i>.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise..</p>
