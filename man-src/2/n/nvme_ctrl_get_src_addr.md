---
title: "nvme_ctrl_get_src_addr(2)"
name: "nvme_ctrl_get_src_addr"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_get_src_addr/"
description: "nvme_ctrl_get_src_addr – Extract src_addr from the c->address string"
---

<p>nvme_ctrl_get_src_addr – Extract src_addr from the c-&gt;address string</p> <h2>SYNOPSIS</h2>
<pre><code>char * nvme_ctrl_get_src_addr (nvme_ctrl_t c , char *src_addr , size_t src_addr_len );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller instance</dd> 
<dt>src_addr</dt> 
<dd>Where to copy the src_addr. Size must be at least INET6_ADDRSTRLEN.</dd> 
<dt>src_addr_len</dt> 
<dd>Length of the buffer <i>src_addr</i>.</dd>
</dl> <h2>RETURN</h2>
<p>Pointer to <i>src_addr</i> on success. NULL on failure to extract the src_addr.</p>
