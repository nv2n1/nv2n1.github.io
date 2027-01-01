---
title: "nvme_mi_admin_identify_partial(2)"
name: "nvme_mi_admin_identify_partial"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_identify_partial/"
description: "nvme_mi_admin_identify_partial – Perform an Admin identify command, and retrieve partial response data."
---

<p>nvme_mi_admin_identify_partial – Perform an Admin identify command, and retrieve partial response data.</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_identify_partial (nvme_mi_ctrl_t ctrl , struct nvme_identify_args *args , off_t offset , size_t size );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to process identify command</dd> 
<dt>args</dt> 
<dd>Identify command arguments</dd> 
<dt>offset</dt> 
<dd>offset of identify data to retrieve from response</dd> 
<dt>size</dt> 
<dd>size of identify data to return</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Perform an Identify command, using the Identify command parameters in <i>args</i>. The <i>offset</i> and <i>size</i> arguments allow the caller to retrieve part of the identify response. See NVMe-MI section 6.2 for the semantics (and some handy diagrams) of the offset &amp; size parameters.</p>
<p>Will return an error if the length of the response data (from the controller) did not match <i>size</i>.</p>
<p>Unless you're performing a vendor-unique identify command, You'll probably want to use one of the identify helpers (nvme_mi_admin_identify, nvme_mi_admin_identify_cns_nsid, or nvme_mi_admin_identify_&lt;type&gt;) instead of this. If the type of your identify command is standardized but not yet supported by libnvme-mi, please contact the maintainers.</p>
<p>See: <i>struct nvme_identify_args</i></p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
