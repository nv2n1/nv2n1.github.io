---
title: "llapi_open_by_fid_at(3)"
name: "llapi_open_by_fid_at"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_open_by_fid_at/"
description: "llapi_open_by_fid, llapi_open_by_fid_at – open a file descriptor from a File Identifier"
---

<p>llapi_open_by_fid, llapi_open_by_fid_at – open a file descriptor from a File Identifier</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_open_by_fid(const char *mntpath, struct lu_fid *fid, int oflag);
int llapi_open_by_fid_at(int dir_fd, struct lu_fid *fid, int oflag);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_open_by_fid()</b> opens a file descriptor in the filesystem mountpoint referenced by <i>path</i> for the file identified by <i>fid</i>, using the open file flags in <i>oflag</i> (as with the normal <b><a href="/docs/linux/man/2-open/">open</a></b>(2) call).</p>
<p><b>llapi_open_by_fid_at()</b> opens a file descriptor on <i>fid</i> in the filesystem referenced by the open file descriptor <i>dir_fd</i>. This is similar to the <i>open_by_handle_at</i>(3) system call that can open files by their NFS file handle. If <i>dir_fd</i> is <b>AT_CWD</b> then the open is performed against the local working directory.</p> <h2>RETURN VALUES</h2>
<p>returns file descriptor number or a negative errno value on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>-EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd> 
<dt><b>-ENOMEM</b></dt> 
<dd>No memory was available during operation.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_open_by_fid()</b> and <b>llapi_open_by_fid_at()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.4.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_fd2fid</b>(3), <b>llapi_fid_parse</b>(3), <b>llapi_fid2path</b>(3), <b>llapi_path2fid</b>(3), <b>open_by_handle_at</b>(3), <b>lustreapi</b>(7)</p>
