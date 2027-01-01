---
title: "nvme_lockdown(2)"
name: "nvme_lockdown"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lockdown/"
description: "nvme_lockdown – Issue lockdown command"
---

<p>nvme_lockdown – Issue lockdown command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_lockdown (struct nvme_lockdown_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_lockdown_args</i> argument structure</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
