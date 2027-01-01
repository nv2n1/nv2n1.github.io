---
title: "nvme_mi_admin_get_log_device_self_test(2)"
name: "nvme_mi_admin_get_log_device_self_test"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_device_self_test/"
description: "nvme_mi_admin_get_log_device_self_test – Retrieve the device self test log"
---

<p>nvme_mi_admin_get_log_device_self_test – Retrieve the device self test log</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_device_self_test (nvme_mi_ctrl_t ctrl , struct nvme_self_test_log *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>log</dt> 
<dd>Userspace address of the log payload</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The log page indicates the status of an in progress self test and the percent complete of that operation, and the results of the previous 20 self-test operations.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
