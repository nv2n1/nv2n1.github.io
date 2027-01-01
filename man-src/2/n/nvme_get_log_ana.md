---
title: "nvme_get_log_ana(2)"
name: "nvme_get_log_ana"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_log_ana/"
description: "nvme_get_log_ana – Retrieve Asymmetric Namespace Access log page"
---

<p>nvme_get_log_ana – Retrieve Asymmetric Namespace Access log page</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_log_ana (int fd , enum nvme_log_ana_lsp lsp , bool rae , __u64 offset , __u32 len , void *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>lsp</dt> 
<dd>Log specific, see <i>enum nvme_get_log_ana_lsp</i></dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>offset</dt> 
<dd>Offset to the start of the log page</dd> 
<dt>len</dt> 
<dd>The allocated length of the log page</dd> 
<dt>log</dt> 
<dd>User address to store the ana log</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This log consists of a header describing the log and descriptors containing the asymmetric namespace access information for ANA Groups that contain namespaces that are attached to the controller processing the command.</p>
<p>See <i>struct nvme_ana_log</i> for the definition of the returned structure.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
