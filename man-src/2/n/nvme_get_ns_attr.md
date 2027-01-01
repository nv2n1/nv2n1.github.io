---
title: "nvme_get_ns_attr(2)"
name: "nvme_get_ns_attr"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_ns_attr/"
description: "nvme_get_ns_attr – Read namespace sysfs attribute"
---

<p>nvme_get_ns_attr – Read namespace sysfs attribute</p> <h2>SYNOPSIS</h2>
<pre><code>char * nvme_get_ns_attr (nvme_ns_t n , const char *attr );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>n</dt> 
<dd>nvme_ns_t object</dd> 
<dt>attr</dt> 
<dd>sysfs attribute name</dd>
</dl> <h2>RETURN</h2>
<p>String with the contents of <i>attr</i> or NULL in case of an empty value or in case of an error (indicated by non-zero errno code).</p>
