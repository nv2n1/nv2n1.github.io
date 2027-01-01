---
title: "nvme_security_receive(2)"
name: "nvme_security_receive"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_security_receive/"
description: "nvme_security_receive – Security Receive command"
---

<p>nvme_security_receive – Security Receive command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_security_receive (struct nvme_security_receive_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_security_receive</i> argument structure</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
