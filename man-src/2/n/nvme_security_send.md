---
title: "nvme_security_send(2)"
name: "nvme_security_send"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_security_send/"
description: "nvme_security_send – Security Send command"
---

<p>nvme_security_send – Security Send command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_security_send (struct nvme_security_send_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_security_send</i> argument structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The Security Send command transfers security protocol data to the controller. The data structure transferred to the controller as part of this command contains security protocol specific commands to be performed by the controller. The data structure transferred may also contain data or parameters associated with the security protocol commands.</p>
<p>The security data is protocol specific and is not defined by the NVMe specification.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
