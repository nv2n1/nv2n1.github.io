---
title: "nvme_mi_mi_xfer(2)"
name: "nvme_mi_mi_xfer"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_mi_xfer/"
description: "nvme_mi_mi_xfer – Raw mi transfer interface."
---

<p>nvme_mi_mi_xfer – Raw mi transfer interface.</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_mi_xfer (nvme_mi_ep_t ep , struct nvme_mi_mi_req_hdr *mi_req , size_t req_data_size , struct nvme_mi_mi_resp_hdr *mi_resp , size_t *resp_data_size );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ep</dt> 
<dd>endpoint to send the MI command to</dd> 
<dt>mi_req</dt> 
<dd>request data</dd> 
<dt>req_data_size</dt> 
<dd>size of request data payload</dd> 
<dt>mi_resp</dt> 
<dd>buffer for response data</dd> 
<dt>resp_data_size</dt> 
<dd>size of response data buffer, updated to received size</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Performs an arbitrary NVMe MI command, using the provided request data, in <i>mi_req</i>. The size of the request data *payload* is specified in <i>req_data_size</i> - this does not include the standard header length (so a header-only request would have a size of 0). Note that the Management Request Doublewords are considered part of the header data.</p>
<p>On success, response data is stored in <i>mi_resp</i>, which has an optional appended payload buffer of <i>resp_data_size</i> bytes. The actual payload size transferred will be stored in <i>resp_data_size</i>. This size does not include the MI response header, so 0 represents no payload.</p>
<p>See: <i>struct nvme_mi_mi_req_hdr</i> and <i>struct nvme_mi_mi_resp_hdr</i>.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise..</p>
