---
title: "nvme_mi_admin_get_ana_log_atomic(2)"
name: "nvme_mi_admin_get_ana_log_atomic"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_ana_log_atomic/"
description: "nvme_mi_admin_get_ana_log_atomic – Retrieve Asymmetric Namespace Access log page atomically"
---

<p>nvme_mi_admin_get_ana_log_atomic – Retrieve Asymmetric Namespace Access log page atomically</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_ana_log_atomic (nvme_mi_ctrl_t ctrl , bool rgo , bool rae , unsigned int retries , struct nvme_ana_log *log , __u32 *len );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>rgo</dt> 
<dd>Whether to retrieve ANA groups only (no NSIDs)</dd> 
<dt>rae</dt> 
<dd>Whether to retain asynchronous events</dd> 
<dt>retries</dt> 
<dd>The maximum number of times to retry on log page changes</dd> 
<dt>log</dt> 
<dd>Pointer to a buffer to receive the ANA log page</dd> 
<dt>len</dt> 
<dd>Input: the length of the log page buffer. Output: the actual length of the ANA log page.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>See <i>struct nvme_ana_log</i> for the definition of the returned structure.</p> <h2>RETURN</h2>
<p>If successful, returns 0 and sets *len to the actual log page length. If unsuccessful, returns the nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise. Sets errno = EINVAL if retries == 0. Sets errno = EAGAIN if unable to read the log page atomically because chgcnt changed during each of the retries attempts. Sets errno = ENOSPC if the full log page does not fit in the provided buffer.</p>
