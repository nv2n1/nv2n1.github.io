---
title: "nvme_get_log_supported_log_pages(2)"
name: "nvme_get_log_supported_log_pages"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_log_supported_log_pages/"
description: "nvme_get_log_supported_log_pages – Retrieve nmve supported log pages"
---

<p>nvme_get_log_supported_log_pages – Retrieve nmve supported log pages</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_log_supported_log_pages (int fd , bool rae , struct nvme_supported_log_pages *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>log</dt> 
<dd>Array of LID supported and Effects data structures</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
