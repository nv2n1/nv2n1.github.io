---
title: "llapi_pcc_clear(3)"
name: "llapi_pcc_clear"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_pcc_clear/"
description: "llapi_pcc_clear – Remove all PCC backends from a client"
---

<p>llapi_pcc_clear – Remove all PCC backends from a client</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_pcc_clear(const char *mntpath,
                    enum lu_pcc_cleanup_flags flags);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>llapi_pcc_clear()</b> deletes all PCC backends on the client with the mount point referenced by <i>mntpath</i>. Refer to <b>llapi_pcc_del()</b> for the usage of the input parameter <i>flags</i>.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_pcc_clear()</b> returns 0 on success or a negative errno on failure.</p> <h2>ERRORS</h2>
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
<p><b>llapi_pcc_clear()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.16.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_pcc_del</b>(3), <b>lustreapi</b>(7)</p>
