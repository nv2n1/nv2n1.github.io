---
title: "nvme_mi_admin_identify_primary_ctrl(2)"
name: "nvme_mi_admin_identify_primary_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_identify_primary_ctrl/"
description: "nvme_mi_admin_identify_primary_ctrl – Perform an Admin identify for primary controller capabilities data structure."
---

<p>nvme_mi_admin_identify_primary_ctrl – Perform an Admin identify for primary controller capabilities data structure.</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_identify_primary_ctrl (nvme_mi_ctrl_t ctrl , __u16 cntid , struct nvme_primary_ctrl_cap *cap );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to process identify command</dd> 
<dt>cntid</dt> 
<dd>Controller ID to specify</dd> 
<dt>cap</dt> 
<dd>Primary Controller Capabilities data structure to populate</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Perform an Identify command to get the Primary Controller Capabilities data for the controller specified by <i>cntid</i></p>
<p>Will return an error if the length of the response data (from the controller) is not a full <i>NVME_IDENTIFY_DATA_SIZE</i>, so <i>cap</i> will be be fully populated on success.</p>
<p>See: <i>struct nvme_primary_ctrl_cap</i></p> <h2>RETURN</h2>
<p>0 on success, non-zero on failure</p>
