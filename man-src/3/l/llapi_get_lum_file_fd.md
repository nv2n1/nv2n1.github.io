---
title: "llapi_get_lum_file_fd(3)"
name: "llapi_get_lum_file_fd"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_get_lum_file_fd/"
description: "llapi_get_lum_file_fd, llapi_get_lum_dir_fd, llapi_get_lum_file, llapi_get_lum_dir – get valid file attributes and LOV stripe information to the user."
---

<p>llapi_get_lum_file_fd, llapi_get_lum_dir_fd, llapi_get_lum_file, llapi_get_lum_dir – get valid file attributes and LOV stripe information to the user.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_get_lum_file_fd(int dir_fd, const char *fname,
                          __u64 *valid, lstatx_t *statx,
                          struct lov_user_md *lum,
                          size_t lumsize);
int llapi_get_lum_dir_fd(int dir_fd, __u64 *valid,
                         lstatx_t *statx, struct lov_user_md *lum,
                         size_t lumsize);
int llapi_get_lum_file(const char *path, __u64 *valid,
                       lstatx_t *statx, struct lov_user_md *lum,
                       size_t lumsize);
int llapi_get_lum_dir(const char *path, __u64 *valid,
                      lstatx_t *statx, struct lov_user_md *lum,
                      size_t lumsize);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>llapi_get_lum_file_fd()</b>, <b>llapi_get_lum_dir_fd()</b>, <b>llapi_get_lum_file()</b>, and <b>llapi_get_lum_dir()</b> returns file attributes and LOV stripe information by an ioctl on the dir. <b>dir_fd</b> is a file descriptor that refers to a directory. For function <b>llapi_get_lum_file_fd()</b>, if <b>fname</b> is provided, it is a relative pathname that is interpreted relative to the directory referred to by <b>dir_fd</b>.</p>
<p>The function <b>llapi_get_lum_dir_fd()</b>, <b>llapi_get_lum_file()</b>, and <b>llapi_get_lum_dir()</b> can be used for applications that are only processing a single file or directory referred to by <b>dir_fd</b> or <b>path</b>.</p>
<p>The function <b>llapi_get_lum_file_fd()</b> can be used for applications that process lots of files. It avoids opening, locking, and closing each file on the client if that is not needed. Multiple calls of this llapi can be done on the parent dir referenced by <b>dir_fd</b> with a single open for all files in that directory, and it also does not pollute the client dcache with millions of dentries when traversing a large filesystem.</p>
<p>The stripe information for the target file is returned to the user in the <b>struct lov_user_md</b> pointed to by <b>lum</b> if it is not a NULL pointer. The file attribute information for the target file is returned in the <b>lstatx_t</b> structure pointed to by <b>statx</b> if it is not a NULL pointer. The output argument <b>valid</b> contains the flags to indicate which fields in the returned file attributes have been validly filled in.</p>
<p>The valid flags are as follows:</p>
<dl> 
<dt>OBD_MD_FLSIZE</dt> 
<dd>The returned file size is known strictly correct.</dd> 
<dt>OBD_MD_FLBLOCKS</dt> 
<dd>The returned file blocks is known strictly correct.</dd> 
<dt>OBD_MD_FLLAZYSIZE</dt> 
<dd>The returned file size is approximate, may never have been strictly correct.</dd> 
<dt>OBD_MD_FLLAZYBLOCKS</dt> 
<dd>The returned file blocks is approximate, may never have been strictly correct.</dd> 
<dt>OBD_MD_FLID</dt> 
<dd>The returned object ID is valid.</dd> 
<dt>OBD_MD_FLATIME</dt> 
<dd>The returned access time is valid.</dd> 
<dt>OBD_MD_FLMTIME</dt> 
<dd>The returned data modification time is valid.</dd> 
<dt>OBD_MD_FLCTIME</dt> 
<dd>The returned change time is valid.</dd> 
<dt>OBD_MD_FLBLKSZ</dt> 
<dd>The returned block size is valid.</dd> 
<dt>OBD_MD_FLMODE</dt> 
<dd>The returned access bits (mode &amp; ~S_IFMT) is valid.</dd> 
<dt>OBD_MD_FLTYPE</dt> 
<dd>The returned object type (mode &amp; S_IFMT) is valid.</dd> 
<dt>OBD_MD_FLUID</dt> 
<dd>The returned user ID is valid.</dd> 
<dt>OBD_MD_FLGID</dt> 
<dd>The returned group ID is valid.</dd> 
<dt>OBD_MD_FLFLAGS</dt> 
<dd>The returned flags word is valid.</dd> 
<dt>OBD_MD_FLNLINK</dt> 
<dd>The returned link count is valid.</dd> 
<dt>OBD_MD_FLRDEV</dt> 
<dd>The returned device number is valid.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>llapi_get_lum_file_fd()</b>, <b>llapi_get_lum_dir_fd()</b>, <b>llapi_get_lum_file()</b>, and <b>llapi_get_lum_dir()</b> return 0 on success or a negative errno value on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>-ENOMEM</b></dt> 
<dd>Insufficient memory to complete operation.</dd> 
<dt><b>-EFAULT</b></dt> 
<dd>Memory region is not properly mapped.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>One or more invalid arguments are given.</dd> 
<dt><b>-EOPNOTSUPP</b></dt> 
<dd>The operation is not supported.</dd> 
<dt><b>-ENOTTY</b></dt> 
<dd>File does not reside on a Lustre filesystem.</dd> 
<dt><b>-ENOENT</b></dt> 
<dd><i>path</i> does not exist.</dd> 
<dt><b>-EBADF</b></dt> 
<dd><i>dir_fd</i> is not a valid open file descriptor.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_get_lum_file_fd()</b>, <b>llapi_get_lum_file()</b>, <b>llapi_get_lum_dir_fd()</b> and <b>llapi_get_lum_dir()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.13.0</p> <h2>SEE ALSO</h2>
<p><b>lustreapi</b>(7)</p>
