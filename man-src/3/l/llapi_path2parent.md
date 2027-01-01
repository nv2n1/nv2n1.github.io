---
title: "llapi_path2parent(3)"
name: "llapi_path2parent"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_path2parent/"
description: "llapi_path2parent, llapi_fd2parent – Retrieve <parent FID>/name(s) for an entry in Lustre."
---

<p>llapi_path2parent, llapi_fd2parent – Retrieve &lt;parent FID&gt;/name(s) for an entry in Lustre.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_path2parent(const char *path, unsigned int linkno,
                      struct lu_fid *parent_fid, char *name,
                      size_t name_size);
int llapi_fd2parent(int fd, unsigned int linkno,
                    struct lu_fid *parent_fid, char *name,
                    size_t name_size);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_path2parent()</b> for link number <i>linkno</i> stores the FID of the parent directory into <i>parent_fid</i> and the NUL-terminated name of the entry into the buffer <i>name</i> which is expected to be of size <i>name_size</i>. If <i>linkno</i> should be initialized to <b>-1</b> when starting to iterate over all links of a file. The function <b>llapi_fd2parent()</b> behaves similarly except that it operates on an open file descriptor instead of a path.</p> <h2>RETURN VALUES</h2>
<p>0 is returned on success or a negative errno value on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>-ENODATA</b></dt> 
<dd>linkno has reached the total link count of the file.</dd> 
<dt><b>-ENOTTY</b></dt> 
<dd><i>path</i> or <i>fd</i> does not reside on a Lustre filesystem.</dd> 
<dt><b>-ENOENT</b></dt> 
<dd><i>path</i> does not exist.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd> 
<dt><b>-EOVERFLOW</b></dt> 
<dd>The given buffer was too small to hold the pathname.</dd> 
<dt><b>-EPERM</b></dt> 
<dd>The file cannot be open by user or CAP_DAC_READ_SEARCH is not granted.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_path2parent()</b> and <b>llapi_fd2parent()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.4.0</p> <h2>SEE ALSO</h2>
<p><b>lfs-path2fid</b>(1), <b>llapi_fid2path</b>(3), <b>llapi_path2fid</b>(3), <b>lustreapi</b>(7)</p>
