---
title: "nvme_get_directive_receive_length(2)"
name: "nvme_get_directive_receive_length"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_directive_receive_length/"
description: "nvme_get_directive_receive_length – Get directive receive length"
---

<p>nvme_get_directive_receive_length – Get directive receive length</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_directive_receive_length (enum nvme_directive_dtype dtype , enum nvme_directive_receive_doper doper , __u32 *len );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>dtype</dt> 
<dd>Directive type, see <i>enum nvme_directive_dtype</i></dd> 
<dt>doper</dt> 
<dd>Directive receive operation, see <i>enum nvme_directive_receive_doper</i></dd> 
<dt>len</dt> 
<dd>On success, set to this directives payload length in bytes.</dd>
</dl> <h2>RETURN</h2>
<p>0 on success, -1 with errno set to EINVAL if the function did not recognize <i>dtype</i> or <i>doper</i>.</p>
