---
title: "nvme_get_ana_log_len(2)"
name: "nvme_get_ana_log_len"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_ana_log_len/"
description: "nvme_get_ana_log_len – Retrieve size of the current ANA log"
---

<p>nvme_get_ana_log_len – Retrieve size of the current ANA log</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_ana_log_len (int fd , size_t *analen );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>analen</dt> 
<dd>Pointer to where the length will be set on success</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
