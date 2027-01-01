---
title: "nvme_errno_to_string(2)"
name: "nvme_errno_to_string"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_errno_to_string/"
description: "nvme_errno_to_string – Returns string describing nvme connect failures"
---

<p>nvme_errno_to_string – Returns string describing nvme connect failures</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvme_errno_to_string (int err );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>err</dt> 
<dd>Returned error code from <b>nvme_add_ctrl</b></dd>
</dl> <h2>RETURN</h2>
<p>String representation of the nvme connect error codes</p>
