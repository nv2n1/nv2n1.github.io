---
title: "llapi_pcc_del(3)"
name: "llapi_pcc_del"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_pcc_del/"
description: "llapi_pcc_del – Delete a PCC backend from a client"
---

<p>llapi_pcc_del – Delete a PCC backend from a client</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_pcc_del(const char *mntpath, const char *pccpath,
                  enum lu_pcc_cleanup_flags flags);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>llapi_pcc_del()</b> deletes a PCC backend referenced by <i>pccpath</i> on the client with the mount point of <i>mntpath</i>. By default, when removing a PCC backend from a client, the action is to scan the PCC backend fs, uncache (detach and remove) all scanned PCC copies from PCC by FIDs. The input parameter <i>flags</i> currently only has one value <b>PCC_CLEANUP_FL_KEEP_DATA</b> that means it removes the PCC backend from the Lustre client, but retains the data on the cache. In this case, the PCC-RW backend falls back as a traditional HSM storage solution and the file data is still accessible as long as the copytool is still running at this client.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_pcc_del()</b> returns 0 on success or a negative errno value on failure.</p> <h2>ERRORS</h2>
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
<p><b>llapi_pcc_del()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.16.0</p> <h2>SEE ALSO</h2>
<p><b>lustreapi</b>(7)</p>
