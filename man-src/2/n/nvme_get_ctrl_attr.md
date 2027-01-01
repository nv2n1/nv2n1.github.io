---
title: "nvme_get_ctrl_attr(2)"
name: "nvme_get_ctrl_attr"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_ctrl_attr/"
description: "nvme_get_ctrl_attr – Read controller sysfs attribute"
---

<p>nvme_get_ctrl_attr – Read controller sysfs attribute</p> <h2>SYNOPSIS</h2>
<pre><code>char * nvme_get_ctrl_attr (nvme_ctrl_t c , const char *attr );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller instance</dd> 
<dt>attr</dt> 
<dd>sysfs attribute name</dd>
</dl> <h2>RETURN</h2>
<p>String with the contents of <i>attr</i> or NULL in case of an empty value or in case of an error (indicated by non-zero errno code).</p>
