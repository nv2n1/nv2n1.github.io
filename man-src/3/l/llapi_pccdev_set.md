---
title: "llapi_pccdev_set(3)"
name: "llapi_pccdev_set"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_pccdev_set/"
description: "llapi_pccdev_set – Add/delete a PCC backend on a client"
---

<p>llapi_pccdev_set – Add/delete a PCC backend on a client</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_pccdev_set(const char *path, const char *cmd);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>llapi_pccdev_set()</b> adds or deletes a PCC backend on the client with the mount point referenced by <i>path</i>. The input argument <i>cmd</i> could be in the following forms:</p>
<dl> 
<dt><b>&quot;add $PCCPATH $PARAM&quot;</b></dt> 
<dd>Add a PCC backend referenced by the HSM root path <i>$PCCPATH</i>.</dd> 
<dt><b>&quot;del $PCCPATH&quot;</b></dt> 
<dd>Delete a PCC backend referenced by the HSM root path <i>$PCCPATH</i>.</dd> 
<dt><b>&quot;clear&quot;</b></dt> 
<dd>Clear and remove all PCC backends on a client.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>llapi_pccdev_set()</b> return 0 on success or a negative errno value on failure.</p> <h2>ERRORS</h2>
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
<p><b>llapi_pccdev_set()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.13.0</p> <h2>SEE ALSO</h2>
<p><b>lustreapi</b>(7)</p>
