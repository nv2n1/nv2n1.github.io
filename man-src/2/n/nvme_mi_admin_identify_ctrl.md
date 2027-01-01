---
title: "nvme_mi_admin_identify_ctrl(2)"
name: "nvme_mi_admin_identify_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_identify_ctrl/"
description: "nvme_mi_admin_identify_ctrl – Perform an Admin identify for a controller"
---

<p>nvme_mi_admin_identify_ctrl – Perform an Admin identify for a controller</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_identify_ctrl (nvme_mi_ctrl_t ctrl , struct nvme_id_ctrl *id );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to process identify command</dd> 
<dt>id</dt> 
<dd>Controller identify data to populate</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Perform an Identify command, for the controller specified by <i>ctrl</i>, writing identify data to <i>id</i>.</p>
<p>Will return an error if the length of the response data (from the controller) is not a full <i>NVME_IDENTIFY_DATA_SIZE</i>, so <i>id</i> will be fully populated on success.</p>
<p>See: <i>struct nvme_id_ctrl</i></p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
