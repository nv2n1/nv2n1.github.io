---
title: "llapi_pcc_attach_fid_str(3)"
name: "llapi_pcc_attach_fid_str"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_pcc_attach_fid_str/"
description: "llapi_pcc_attach, llapi_pcc_attach_fid, llapi_pcc_attach_fid_str – attach a file into PCC"
---

<p>llapi_pcc_attach, llapi_pcc_attach_fid, llapi_pcc_attach_fid_str – attach a file into PCC</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_pcc_attach(const char *path, __u32 id,
                     enum lu_pcc_type type);
int llapi_pcc_attach_fid(const char *mntpath, const struct lu_fid *fid,
                         __u32 id, enum lu_pcc_type type);
int llapi_pcc_attach_fid_str(const char *mntpath, const char *fidstr,
                             __u32 id, enum lu_pcc_type type);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>llapi_pcc_attach()</b>, <b>llapi_pcc_attach_fid()</b> and <b>llapi_pcc_attach_fid_str()</b> tries to attach the file referenced by <i>path</i>, <i>fid</i>, or <i>fidstr</i> into PCC backend. PCC provides a group of local caches and works in two modes: RW-PCC enables a read-write cache on the local SSDs of a single client; RO-PCC provides a read-only cache on the local SSDs of multiple clients. For RW-PCC, the argument <i>id</i> is the archive ID of the copytool agent running on this client. By default, RO-PCC attach ID is setting same with RW-PCC attach ID for a PCC backend if it is also used as read-only caching. The attach mode is specified by <i>type</i> argument, which is a <b>enum lu_pcc_type</b> data structure, which contains the following values:</p>
<pre>	LU_PCC_NONE
	LU_PCC_READWRITE
	LU_PCC_READONLY</pre>
<dl> 
<dt>LU_PCC_NONE</dt> 
<dd>means that the file is not cached on PCC.</dd> 
<dt>LU_PCC_READWRITE</dt> 
<dd>means RW-PCC mode.</dd> 
<dt>LU_PCC_READONLY</dt> 
<dd>means RO-PCC mode.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>llapi_pcc_attach()</b> return 0 on success or a negative errno value on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>-ENOMEM</b></dt> 
<dd>Insufficient memory to complete operation.</dd> 
<dt><b>-EFAULT</b></dt> 
<dd>Memory region is not properly mapped.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>One or more invalid arguments are given.</dd> 
<dt><b>-EOPNOTSUPP</b></dt> 
<dd>PCC attach operation is not supported.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_pcc_attach()</b>, <b>llapi_pcc_attach_fid()</b> and <b>llapi_pcc_attach_fid_str()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.13.0</p> <h2>SEE ALSO</h2>
<p><b>lustreapi</b>(7)</p>
