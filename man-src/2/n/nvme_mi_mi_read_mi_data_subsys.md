---
title: "nvme_mi_mi_read_mi_data_subsys(2)"
name: "nvme_mi_mi_read_mi_data_subsys"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_mi_read_mi_data_subsys/"
description: "nvme_mi_mi_read_mi_data_subsys – Perform a Read MI Data Structure command, retrieving subsystem data."
---

<p>nvme_mi_mi_read_mi_data_subsys – Perform a Read MI Data Structure command, retrieving subsystem data.</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_mi_read_mi_data_subsys (nvme_mi_ep_t ep , struct nvme_mi_read_nvm_ss_info *s );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ep</dt> 
<dd>endpoint for MI communication</dd> 
<dt>s</dt> 
<dd>subsystem information to populate</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieves the Subsystem information - number of external ports and NVMe version information. See <i>struct nvme_mi_read_nvm_ss_info</i>.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise..</p>
