---
title: "nvme_status_equals(2)"
name: "nvme_status_equals"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_status_equals/"
description: "nvme_status_equals – helper to check a status against a type and value"
---

<p>nvme_status_equals – helper to check a status against a type and value</p> <h2>SYNOPSIS</h2>
<pre><code>__u32 nvme_status_equals (int status , enum nvme_status_type type , unsigned int value );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>status</dt> 
<dd>the (non-negative) return value from the NVMe API</dd> 
<dt>type</dt> 
<dd>the status type</dd> 
<dt>value</dt> 
<dd>the status value</dd>
</dl> <h2>RETURN</h2>
<p>true if <i>status</i> is of the specified type and value</p>
