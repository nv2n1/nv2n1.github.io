---
title: "nvme_mi_admin_identify_secondary_ctrl_list(2)"
name: "nvme_mi_admin_identify_secondary_ctrl_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_identify_secondary_ctrl_list/"
description: "nvme_mi_admin_identify_secondary_ctrl_list – Perform an Admin identify for a secondary controller list."
---

<p>nvme_mi_admin_identify_secondary_ctrl_list – Perform an Admin identify for a secondary controller list.</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_identify_secondary_ctrl_list (nvme_mi_ctrl_t ctrl , __u16 cntid , struct nvme_secondary_ctrl_list *list );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to process identify command</dd> 
<dt>cntid</dt> 
<dd>Controller ID to specify list start</dd> 
<dt>list</dt> 
<dd>List data to populate</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Perform an Identify command, for the secondary controllers associated with the current primary controller. Only entries with IDs greater than or equal to <i>cntid</i> are returned.</p>
<p>Will return an error if the length of the response data (from the controller) is not a full <i>NVME_IDENTIFY_DATA_SIZE</i>, so <i>list</i> will be be fully populated on success.</p>
<p>See: <i>struct nvme_secondary_ctrl_list</i></p> <h2>RETURN</h2>
<p>0 on success, non-zero on failure</p>
