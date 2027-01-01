---
title: "nvme_mi_admin_identify_cns_nsid(2)"
name: "nvme_mi_admin_identify_cns_nsid"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_identify_cns_nsid/"
description: "nvme_mi_admin_identify_cns_nsid – Perform an Admin identify command using specific CNS/NSID parameters."
---

<p>nvme_mi_admin_identify_cns_nsid – Perform an Admin identify command using specific CNS/NSID parameters.</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_identify_cns_nsid (nvme_mi_ctrl_t ctrl , enum nvme_identify_cns cns , __u32 nsid , void *data );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to process identify command</dd> 
<dt>cns</dt> 
<dd>Controller or Namespace Structure, specifying identified object</dd> 
<dt>nsid</dt> 
<dd>namespace ID</dd> 
<dt>data</dt> 
<dd>buffer for identify data response</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Perform an Identify command, using the CNS specifier <i>cns</i>, and the namespace ID <i>nsid</i> if required by the CNS type.</p>
<p>Stores the identify data in <i>data</i>, which is expected to be a buffer of <i>NVME_IDENTIFY_DATA_SIZE</i> bytes.</p>
<p>Will return an error if the length of the response data (from the controller) is not a full <i>NVME_IDENTIFY_DATA_SIZE</i>.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
