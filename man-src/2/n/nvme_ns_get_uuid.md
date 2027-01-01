---
title: "nvme_ns_get_uuid(2)"
name: "nvme_ns_get_uuid"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_get_uuid/"
description: "nvme_ns_get_uuid – UUID of a namespace"
---

<p>nvme_ns_get_uuid – UUID of a namespace</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_ns_get_uuid (nvme_ns_t n , unsigned char out[NVME_UUID_LEN] );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>n</dt> 
<dd>Namespace instance</dd> 
<dt>out</dt> 
<dd>buffer for the UUID</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Copies the namespace's uuid into <i>out</i></p>
