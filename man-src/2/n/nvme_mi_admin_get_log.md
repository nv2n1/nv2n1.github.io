---
title: "nvme_mi_admin_get_log(2)"
name: "nvme_mi_admin_get_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log/"
description: "nvme_mi_admin_get_log – Retrieve log page data from controller"
---

<p>nvme_mi_admin_get_log – Retrieve log page data from controller</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log (nvme_mi_ctrl_t ctrl , struct nvme_get_log_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>args</dt> 
<dd>Get Log Page command arguments</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Performs a Get Log Page Admin command as specified by <i>args</i>. Response data is stored in <i>args-&gt;data</i>, which should be a buffer of <i>args-&gt;data_len</i> bytes. Resulting data length is stored in <i>args-&gt;data_len</i> on successful command completion.</p>
<p>This request may be implemented as multiple log page commands, in order to fit within MI message-size limits.</p>
<p>See: <i>struct nvme_get_log_args</i></p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
