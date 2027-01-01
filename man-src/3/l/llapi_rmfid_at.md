---
title: "llapi_rmfid_at(3)"
name: "llapi_rmfid_at"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_rmfid_at/"
description: "llapi_rmfid, llapi_rmfid_at – Remove files by their FIDs in Lustre."
---

<p>llapi_rmfid, llapi_rmfid_at – Remove files by their FIDs in Lustre.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_rmfid(const char *path, struct fid_array *fa);
int llapi_rmfid_at(int fd, struct fid_array *fa);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_rmfid()</b> tries to remove <i>fa-&gt;fa_nr</i> Lustre files by FIDs stored in <i>fa-&gt;fa_fids</i> All file's hardlinks are subject to removal. This functionality is available only for root or regular users on filesystems mounted with <i>user_fid2path</i> mount option to delete files that they own and are in a directory in which they have write permission.</p>
<p><b>llapi_rmfid_at()</b> Is similar to <i>llapi_rmfid.</i> It tries to remove Lustre files by FIDs stored in <i>fa-&gt;fa_fids</i> where path or device is pointed by an already verified <i>fd.</i></p> <h2>RETURN VALUES</h2>
<p><b>llapi_rmfid()</b> and <b>llapi_rmfid_at()</b> return 0 on success or a negative errno value on failure. Result for each file is stored in the corresponding <i>fa-&gt;fa_fid[N].f_ver</i></p> <h2>ERRORS</h2>
<dl> 
<dt><b>-ENOENT</b></dt> 
<dd><i>file</i> does not exist.</dd> 
<dt><b>-EBUSY</b></dt> 
<dd>file is open and can't be removed</dd> 
<dt><b>-EPERM</b></dt> 
<dd>The file cannot be open by user or CAP_DAC_READ_SEARCH is not granted.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>Invalid FID is passed</dd> 
<dt><b>-ENOMEM</b></dt> 
<dd>Not enough memory to process the request</dd> 
<dt><b>-ENOTTY</b></dt> 
<dd><i>file</i> may not point to a Lustre filesystem mountpoint</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_rmfid()</b> and <b>llapi_rmfid_at()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.13.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_rmfid_at</b>(3), <b>lustreapi</b>(7)</p>
