---
title: "nvme_lm_migration_send(2)"
name: "nvme_lm_migration_send"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lm_migration_send/"
description: "nvme_lm_migration_send – Migration Send command"
---

<p>nvme_lm_migration_send – Migration Send command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_lm_migration_send (struct nvme_lm_migration_send_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_lm_migration_send_args</i> argument structure</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
