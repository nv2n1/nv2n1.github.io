---
title: "llapi_pccdev_get(3)"
name: "llapi_pccdev_get"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_pccdev_get/"
description: "llapi_pccdev_get – List all PCC backends on a client"
---

<p>llapi_pccdev_get – List all PCC backends on a client</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_pccdev_get(const char *path);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>llapi_pccdev_get()</b> lists all PCC backends on the client with the mount point referenced by <i>path</i>, and output the results to stdout in YAML format.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_pccdev_get()</b> return 0 on success or a negative errno value on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>-ENOMEM</b></dt> 
<dd>Insufficient memory to complete operation.</dd> 
<dt><b>-EFAULT</b></dt> 
<dd>Memory region is not properly mapped.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>One or more invalid arguments are given.</dd> 
<dt><b>-EOPNOTSUPP</b></dt> 
<dd>PCC backend operation is not supported.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_pccdev_get()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.13.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_pccdev_set</b>(3), <b>lustreapi</b>(7)</p>
