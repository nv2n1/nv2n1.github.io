---
title: "nvme_mi_admin_get_log_error(2)"
name: "nvme_mi_admin_get_log_error"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_error/"
description: "nvme_mi_admin_get_log_error – Retrieve nvme error log"
---

<p>nvme_mi_admin_get_log_error – Retrieve nvme error log</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_error (nvme_mi_ctrl_t ctrl , unsigned int nr_entries , bool rae , struct nvme_error_log_page *err_log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>nr_entries</dt> 
<dd>Number of error log entries allocated</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>err_log</dt> 
<dd>Array of error logs of size 'entries'</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This log page describes extended error information for a command that completed with error, or may report an error that is not specific to a particular command.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
