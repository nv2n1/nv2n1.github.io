---
title: "nvme_directive_recv_identify_parameters(2)"
name: "nvme_directive_recv_identify_parameters"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_directive_recv_identify_parameters/"
description: "nvme_directive_recv_identify_parameters – Directive receive identifier parameters"
---

<p>nvme_directive_recv_identify_parameters – Directive receive identifier parameters</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_directive_recv_identify_parameters (int fd , __u32 nsid , struct nvme_id_directives *id );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace ID</dd> 
<dt>id</dt> 
<dd>Identify parameters buffer</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
