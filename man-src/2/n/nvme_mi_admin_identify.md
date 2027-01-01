---
title: "nvme_mi_admin_identify(2)"
name: "nvme_mi_admin_identify"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_identify/"
description: "nvme_mi_admin_identify – Perform an Admin identify command."
---

<p>nvme_mi_admin_identify – Perform an Admin identify command.</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_identify (nvme_mi_ctrl_t ctrl , struct nvme_identify_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to process identify command</dd> 
<dt>args</dt> 
<dd>Identify command arguments</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Perform an Identify command, using the Identify command parameters in <i>args</i>. Stores the identify data in -&gt;data, and (if set) the result from cdw0 into args-&gt;result.</p>
<p>Will return an error if the length of the response data (from the controller) is not a full <i>NVME_IDENTIFY_DATA_SIZE</i>.</p>
<p>See: <i>struct nvme_identify_args</i></p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
