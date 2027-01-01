---
title: "nvme_ns_get_ctrl(2)"
name: "nvme_ns_get_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_get_ctrl/"
description: "nvme_ns_get_ctrl – &nvme_ctrl_t of a namespace"
---

<p>nvme_ns_get_ctrl – &amp;nvme_ctrl_t of a namespace</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_ctrl_t nvme_ns_get_ctrl (nvme_ns_t n );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>n</dt> 
<dd>Namespace instance</dd>
</dl> <h2>DESCRIPTION</h2>
<p>nvme_ctrl_t object may be NULL for a multipathed namespace</p> <h2>RETURN</h2>
<p>nvme_ctrl_t object of <i>n</i> if present</p>
