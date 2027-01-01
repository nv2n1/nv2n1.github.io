---
title: "nvme_set_root(2)"
name: "nvme_set_root"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_root/"
description: "nvme_set_root – Set nvme_root_t context"
---

<p>nvme_set_root – Set nvme_root_t context</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_set_root (nvme_root_t r );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>r</dt> 
<dd>nvme_root_t context</dd>
</dl> <h2>DESCRIPTION</h2>
<p>In order to be able to log from code paths where no root object is passed in via the arguments use the the default one which can be set via this call. When creating a new root object with <i>nvme_create_root</i> the global root object will be set as well. This means the global root object is always pointing to the latest created root object. Note the first <i>nvme_free_tree</i> call will reset the global root object.</p>
<p>This function is deprecated. Use nvme_init_default_logging or/and nvme_init_logging instead.</p>
