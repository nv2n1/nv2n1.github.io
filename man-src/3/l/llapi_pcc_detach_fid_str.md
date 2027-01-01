---
title: "llapi_pcc_detach_fid_str(3)"
name: "llapi_pcc_detach_fid_str"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_pcc_detach_fid_str/"
description: "llapi_pcc_detach_fid_fd, llapi_pcc_detach_fid, llapi_pcc_detach_fid_str, llapi_pcc_detach_file – detach the given file from PCC"
---

<p>llapi_pcc_detach_fid_fd, llapi_pcc_detach_fid, llapi_pcc_detach_fid_str, llapi_pcc_detach_file – detach the given file from PCC</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_pcc_detach_fid_fd(int dirfd, const struct lu_fid *fid,
                            __u32 flags);
int llapi_pcc_detach_fid(const char *mntpath,
                         const struct lu_fid *fid, __u32 flags);
int llapi_pcc_detach_fid_str(const char *mntpath,
                             const char *fidstr, __u32 flags);
int llapi_pcc_detach_file(const char *path, __u32 flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_pcc_detach_fid_fd()</b>, <b>llapi_pcc_detach_fid()</b>, <b>llapi_pcc_detach_fid_str()</b>, and <b>llapi_pcc_detach_file()</b> detach a cached file from PCC by an ioctl on the directory or the file itself. The file is referenced by <i>fid</i>, <i>fidstr</i>, or <i>path</i>. The directory, which is usually a mount point that the copytool already has opened, is referenced by <i>dirfd</i>, <i>mntpath</i>, <i>path</i>. The detach flags are specified by <i>flags</i> argument, which is a <b>enum lu_pcc_detach_flags</b> data structure, which contains the following values:</p>
<pre>	PCC_DETACH_FL_NONE			= 0x0,
	PCC_DETACH_FL_UNCACHE		= 0x01,
	PCC_DETACH_FL_KNOWN_READWRITE	= 0x02,
	PCC_DETACH_FL_KNOWN_READONLY	= 0x04,
	PCC_DETACH_FL_CACHE_REMOVED	= 0x08,</pre>
<dl> 
<dt>PCC_DETACH_FL_NONE</dt> 
<dd>means that detach the file from PCC yet retain the data copy on PCC backend.</dd> 
<dt>PCC_DETACH_FL_UNCACHE</dt> 
<dd>means that remove the PCC copy after detach.</dd> 
<dt>PCC_DETACH_FL_KNOWN_READWRITE</dt> 
<dd>means that it is known that the file was once cached as PCC-RW.</dd> 
<dt>PCC_DETACH_FL_KNOWN_READONLY</dt> 
<dd>means that it is known that the file was once cached as PCC-RO.</dd> 
<dt>PCC_DETACH_FL_CACHE_REMOVED</dt> 
<dd>indicates that PCC cached copy is removed. It is used to tell the user space caller that the file is detached and the corresponding PCC copy is removed.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>llapi_pcc_detach_fid_fd()</b>, <b>llapi_pcc_detach_fid()</b>, <b>llapi_pcc_detach_fid_str()</b>, and <b>llapi_pcc_detach_file()</b> return 0 on success or a negative errno value on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>-ENOMEM</b></dt> 
<dd>Insufficient memory to complete operation.</dd> 
<dt><b>-EFAULT</b></dt> 
<dd>Memory region is not properly mapped.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>One or more invalid arguments are given.</dd> 
<dt><b>-EOPNOTSUPP</b></dt> 
<dd>PCC state operation is not supported.</dd> 
<dt><b>-ENOTTY</b></dt> 
<dd>File does not reside on a Lustre filesystem.</dd> 
<dt><b>-ENOENT</b></dt> 
<dd><i>path</i> does not exist.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_pcc_detach_fid_fd()</b>, <b>llapi_pcc_detach_fid()</b>, <b>llapi_pcc_detach_fid_str()</b>, and <b>llapi_pcc_detach_file()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.13.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_pcc_attach</b>(3), <b>lustreapi</b>(7)</p>
