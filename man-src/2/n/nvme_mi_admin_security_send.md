---
title: "nvme_mi_admin_security_send(2)"
name: "nvme_mi_admin_security_send"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_security_send/"
description: "nvme_mi_admin_security_send – Perform a Security Send command on a controller."
---

<p>nvme_mi_admin_security_send – Perform a Security Send command on a controller.</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_security_send (nvme_mi_ctrl_t ctrl , struct nvme_security_send_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to send command to</dd> 
<dt>args</dt> 
<dd>Security Send command arguments</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Performs a Security Send Admin command as specified by <i>args</i>. Response data is stored in <i>args-&gt;data</i>, which should be a buffer of <i>args-&gt;data_len</i> bytes. Resulting data length is stored in <i>args-&gt;data_len</i> on successful command completion.</p>
<p>Security Send data length should not be greater than 4096 bytes to comply with specification limits.</p>
<p>See: <i>struct nvme_get_log_args</i></p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
