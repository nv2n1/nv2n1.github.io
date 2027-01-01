---
title: "nvme_zns_mgmt_send(2)"
name: "nvme_zns_mgmt_send"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_zns_mgmt_send/"
description: "nvme_zns_mgmt_send – ZNS management send command"
---

<p>nvme_zns_mgmt_send – ZNS management send command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_zns_mgmt_send (struct nvme_zns_mgmt_send_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_zns_mgmt_send_args</i> argument structure</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
