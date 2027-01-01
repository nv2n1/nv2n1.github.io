---
title: "nvme_directive_send(2)"
name: "nvme_directive_send"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_directive_send/"
description: "nvme_directive_send – Send directive command"
---

<p>nvme_directive_send – Send directive command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_directive_send (struct nvme_directive_send_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_directive_send_args</i> argument structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Directives is a mechanism to enable host and NVM subsystem or controller information exchange. The Directive Send command transfers data related to a specific Directive Type from the host to the controller.</p>
<p>See the NVMe specification for more information.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
