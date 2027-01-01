---
title: "nvme_status_to_string(2)"
name: "nvme_status_to_string"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_status_to_string/"
description: "nvme_status_to_string – Returns string describing nvme return status."
---

<p>nvme_status_to_string – Returns string describing nvme return status.</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvme_status_to_string (int status , bool fabrics );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>status</dt> 
<dd>Return status from an nvme passthrough command</dd> 
<dt>fabrics</dt> 
<dd>Set to true if <i>status</i> is to a fabrics target.</dd>
</dl> <h2>RETURN</h2>
<p>String representation of the nvme status if it is an nvme status field, or a standard errno string if status is &lt; 0.</p>
