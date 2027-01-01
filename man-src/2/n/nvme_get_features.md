---
title: "nvme_get_features(2)"
name: "nvme_get_features"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_features/"
description: "nvme_get_features – Retrieve a feature attribute"
---

<p>nvme_get_features – Retrieve a feature attribute</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_features (struct nvme_get_features_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_get_features_args</i> argument structure</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
