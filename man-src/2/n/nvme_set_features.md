---
title: "nvme_set_features(2)"
name: "nvme_set_features"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_features/"
description: "nvme_set_features – Set a feature attribute"
---

<p>nvme_set_features – Set a feature attribute</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_set_features (struct nvme_set_features_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_set_features_args</i> argument structure</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
