---
title: "nvme_resv_report(2)"
name: "nvme_resv_report"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_resv_report/"
description: "nvme_resv_report – Send an nvme reservation report"
---

<p>nvme_resv_report – Send an nvme reservation report</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_resv_report (struct nvme_resv_report_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd>struct nvme_resv_report_args argument structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Returns a Reservation Status data structure to memory that describes the registration and reservation status of a namespace. See the definition for the returned structure, <i>struct nvme_reservation_status</i>, for more details.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
