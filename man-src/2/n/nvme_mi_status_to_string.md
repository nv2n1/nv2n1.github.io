---
title: "nvme_mi_status_to_string(2)"
name: "nvme_mi_status_to_string"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_status_to_string/"
description: "nvme_mi_status_to_string – return a string representation of the MI status."
---

<p>nvme_mi_status_to_string – return a string representation of the MI status.</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvme_mi_status_to_string (int status );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>status</dt> 
<dd>MI response status</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Gives a string description of <i>status</i>, as per section 4.1.2 of the NVMe-MI spec. The status value should be of type NVME_STATUS_MI, and extracted from the return value using <b>nvme_status_get_value</b>.</p>
<p>Returned string is const, and should not be <b>free</b>ed.</p> <h2>RETURN</h2>
<p>A string representing the status value</p>
