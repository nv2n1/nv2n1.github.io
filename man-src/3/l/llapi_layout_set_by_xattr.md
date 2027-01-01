---
title: "llapi_layout_set_by_xattr(3)"
name: "llapi_layout_set_by_xattr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_layout_set_by_xattr/"
description: "llapi_layout_file_open, llapi_layout_file_create, llapi_layout_set_by_fd, llapi_layout_set_by_xattr – open and apply a layout to a Lustre file"
---

<p>llapi_layout_file_open, llapi_layout_file_create, llapi_layout_set_by_fd, llapi_layout_set_by_xattr – open and apply a layout to a Lustre file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_layout_file_open(char *path, int open_flags, int mode,
                           const struct llapi_layout *layout);
int llapi_layout_file_create(char *path, int open_flags,
                             int mode,
                             const struct llapi_layout *layout);
int llapi_layout_set_by_fd(int fd,
                           struct llapi_layout *layout);
int llapi_layout_set_by_xattr(int fd, struct lov_user_md *lum);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>llapi_layout_file_open()</b> and <b>llapi_layout_file_create()</b> open and possibly create a file at <i>path</i> with the permissions specified in <i>mode</i> using the Lustre layout attributes in <i>layout</i>. The returned file descriptor may be used in subsequent system calls (<b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2), etc.), and closed with <b><a href="/docs/linux/man/2-close/">close</a></b>(2). One access mode and zero or more file creation flags and file status flags may be bitwise-or'd in <i>open_flags</i>. See <b><a href="/docs/linux/man/2-open/">open</a></b>(2). If <i>layout</i> is non-NULL and <i>path</i> is not on a Lustre filesystem this function will fail and set <b>errno</b> to <b>ENOTTY</b>.</p>
<p>The function <b>llapi_layout_set_by_fd</b> set the <i>layout</i> on an open file or directory specified by <i>fd</i>.</p>
<p>The function call</p>
<p><b> llapi_layout_file_create(path, open_flags, mode, layout)</b></p>
<p>shall be equivalent to:</p>
<p><b> llapi_layout_file_open(path, open_flags|O_CREAT|O_EXCL, mode, layout)</b></p>
<p>The <i>layout</i> and <i>mode</i> will not be applied to a file which already exists. Callers requiring a guarantee that the opened file is created with the specified <i>layout</i> and <i>mode</i> should use <b>llapi_layout_file_create()</b>.</p>
<p>A <b>NULL</b> <i>layout</i> may be specified, in which case the standard Lustre behavior for assigning layouts to newly-created files will apply.</p>
<p>If the pool name attribute of <i>layout</i> has been set, it must refer to an OST pool that exists and contains one or more OSTs, otherwise these functions will fail and set <b>errno</b> to <b>EINVAL</b>. See <b>llapi_layout_pool_name_set</b>(3).</p>
<p>For <b>llapi_layout_set_by_fd(),</b> <i>fd</i> is a valid file descriptor for a file or directory in a Lustre filesystem and <i>layout</i> is a valid Lustre layout to set on the file.</p>
<p>For <b>llapi_layout_set_by_xattr(),</b> <i>fd</i> is a valid file descriptor for a file or a directory in a Lustre filesystem and <i>lum</i> is a valid raw xattr to set on the file.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_layout_file_open()</b> and <b>llapi_layout_file_create()</b> return a new file descriptor, or -1 if an error occurred (in which case, errno is set appropriately).</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOTTY</b></dt> 
<dd><i>path</i> does not reside on a Lustre filesystem.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_layout_file_open()</b> and <b>llapi_layout_file_create()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.7.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-close/">close</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b>llapi_layout_alloc</b>(3), <b>llapi_layout_pool_name_set</b>(3), <b>llapi_layout</b>(7), <b>lustreapi</b>(7)</p>
