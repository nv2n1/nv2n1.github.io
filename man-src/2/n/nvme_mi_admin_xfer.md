---
title: "nvme_mi_admin_xfer(2)"
name: "nvme_mi_admin_xfer"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_xfer/"
description: "nvme_mi_admin_xfer – Raw admin transfer interface."
---

<p>nvme_mi_admin_xfer – Raw admin transfer interface.</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_xfer (nvme_mi_ctrl_t ctrl , struct nvme_mi_admin_req_hdr *admin_req , size_t req_data_size , struct nvme_mi_admin_resp_hdr *admin_resp , off_t resp_data_offset , size_t *resp_data_size );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>controller to send the admin command to</dd> 
<dt>admin_req</dt> 
<dd>request data</dd> 
<dt>req_data_size</dt> 
<dd>size of request data payload</dd> 
<dt>admin_resp</dt> 
<dd>buffer for response data</dd> 
<dt>resp_data_offset</dt> 
<dd>offset into request data to retrieve from controller</dd> 
<dt>resp_data_size</dt> 
<dd>size of response data buffer, updated to received size</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Performs an arbitrary NVMe Admin command, using the provided request data, in <i>admin_req</i>. The size of the request data *payload* is specified in <i>req_data_size</i> - this does not include the standard header length (so a header-only request would have a size of 0).</p>
<p>On success, response data is stored in <i>admin_resp</i>, which has an optional appended payload buffer of <i>resp_data_size</i> bytes. The actual payload transferred will be stored in <i>resp_data_size</i>. These sizes do not include the Admin request header, so 0 represents no payload.</p>
<p>As with all Admin commands, we can request partial data from the Admin Response payload, offset by <i>resp_data_offset</i>.</p>
<p>See: <i>struct nvme_mi_admin_req_hdr</i> and <i>struct nvme_mi_admin_resp_hdr</i>.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise..</p>
