---
title: "llapi_layout_get_by_xattr(3)"
name: "llapi_layout_get_by_xattr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_layout_get_by_xattr/"
description: "llapi_layout_get_by_fd, llapi_layout_get_by_fid, llapi_layout_get_by_path, llapi_layout_get_by_xattr – obtain the layout of a Lustre file"
---

<p>llapi_layout_get_by_fd, llapi_layout_get_by_fid, llapi_layout_get_by_path, llapi_layout_get_by_xattr – obtain the layout of a Lustre file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
struct llapi_layout *llapi_layout_get_by_fd(int fd,
                                     enum llapi_layout_get_flags flags);
struct llapi_layout *llapi_layout_get_by_fid(const char *lustre_path,
                                     const struct lu_fid *fid,
                                     enum llapi_layout_get_flags flags);
struct llapi_layout *llapi_layout_get_by_path(const char *path,
                                     enum llapi_layout_get_flags flags);
struct llapi_layout *llapi_layout_get_by_xattr(void *lov_xattr,
                                     ssize_t lov_xattr_size,
                                     enum llapi_layout_get_flags flags);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>llapi_layout_get_by_xattr()</b>, <b>llapi_layout_get_by_fd()</b>, <b>llapi_layout_get_by_fid()</b>, and <b>llapi_layout_get_by_path()</b> return a pointer to a newly-allocated <b>struct llapi_layout</b> containing the layout information for the file referenced by <i>lov_xattr</i>, <i>fd</i>, <i>fid</i>, or <i>path</i>, respectively. The <b>struct llapi_layout</b> is an opaque entity containing the layout information for a file in a Lustre filesystem. Its internal structure should not be directly accessed by an application. See <b>llapi_layout</b>(7). The pointer should be freed with <b>llapi_layout_free()</b> when it is no longer needed.</p>
<p>For <b>llapi_layout_get_by_xattr()</b>, <i>lov_xattr</i> is a Lustre layout extended attribute (LOV EA) from a file or directory in a Lustre filesystem. The <i>lov_xattr</i> should be the raw xattr without being byte-swapped, since this function will swap it to the local machine endianness properly.</p>
<p>For <b>llapi_layout_get_by_fd()</b>, <i>fd</i> is a valid open file descriptor for a file or directory in a Lustre filesystem.</p>
<p>For <b>llapi_layout_get_by_fid()</b>, <i>lustre_path</i> identifies the Lustre filesystem containing the file represented by <i>fid</i>. It is typically the filesystem root directory, but may also be any path beneath the root. Use the function <b>llapi_path2fid</b>(3) to obtain a <b>struct lu_fid</b> associated with a given path.</p>
<p>The function <b>llapi_layout_get_by_path()</b> accepts a <i>path</i> argument that names a file or directory in a Lustre filesystem.</p>
<p>Zero or more flags may be bitwise-or'd together in <i>flags</i> to control how a layout is retrieved. Currently <b>llapi_layout_get_by_fd()</b> and <b>llapi_layout_get_by_fid()</b> do not accept any values for <i>flags</i>, while <b>llapi_layout_get_by_path()</b> accepts only one flag as follows:</p>
<dl> 
<dt><b>LLAPI_LAYOUT_GET_EXPECTED</b></dt> 
<dd>Unspecified attribute values are replaced by the literal default values that will be assigned when the file is created or first written to. A default value is inherited from the parent directory if the attribute is specified there, otherwise it is inherited from the filesystem root. This flag is only recognized by <b>llapi_layout_get_by_path()</b>. Unspecified attributes may belong to directories and never-written-to files.</dd>
</dl>
<p>By default, layouts report the abstract value <b>LLAPI_LAYOUT_DEFAULT</b> to indicate an unspecified attribute. Use <b>LLAPI_LAYOUT_GET_EXPECTED</b> to discover the expected literal values for new files in a given directory. Do not use it if you need to distinguish between specified and unspecified attributes. The flag has no effect if <i>path</i> names a file or directory with a fully specified layout.</p>
<p>For concreteness, consider a Lustre filesystem with a default stripe size of 1048576 and a default stripe count of 1. A user sets the stripe count for directory D to 2 (thus overriding the filesystem-wide default) but leaves the stripe size unspecified. Newly created files in D inherit a stripe count of 2 from D and a stripe size of 1048576 from the filesystem default. The layout of D returned by <b>llapi_layout_get_by_path(D, 0)</b> has the abstract stripe size value <b>LLAPI_LAYOUT_DEFAULT</b>, since stripe size is unspecified, while <b>llapi_layout_get_by_path(D, LLAPI_LAYOUT_GET_EXPECTED)</b> reports the literal value 1048576. Both forms report a stripe count of 2, since that attribute is specified.</p>
<p>Valid arguments for <i>flags</i> with <b>llapi_layout_get_by_xattr()</b> are:</p>
<dl> 
<dt><b>LLAPI_LAYOUT_GET_CHECK</b></dt> 
<dd>If the <b>LLAPI_LAYOUT_GET_CHECK</b> flag is set, this function will check whether the objects count in lum is consistent with the stripe count in lum. This check only apply to regular files, so it should not be passed if the xattr is a default layout from a directory.</dd> 
<dt><b>LLAPI_LAYOUT_GET_COPY</b></dt> 
<dd>If the <b>LLAPI_LAYOUT_GET_COPY</b> flag is set, this function will use a temporary buffer for byte swapping when necessary, leaving <i>lov_xattr</i> unmodified. Otherwise, the byte swapping will be done to the fields of the <i>lov_xattr</i> buffer directly.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>These functions return a valid pointer on success or <b>NULL</b> on failure with <b>errno</b> set to an appropriate error code.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient storage space is available.</dd> 
<dt><b>ENOTTY</b></dt> 
<dd>File does not reside on a Lustre filesystem.</dd> 
<dt><b>ENOENT</b></dt> 
<dd><i>path</i> does not exist.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The kernel returned less than the expected amount of data.</dd>
</dl> <h2>NOTES</h2>
<p>When using these functions to copy an existing file's layout to create a new file with <b>llapi_layout_file_open (3)</b> for mirroring, migration, or as the template for a new file, <b>llapi_layout_ost_index_reset</b>(3) should be called to reset the OST index values for each component, so that the file copy is not created on exactly the same OSTs as the original file.</p> <h2>AVAILABILITY</h2>
<p><b>llapi_layout_get_by_fd(),</b> <b>llapi_layout_get_by_fid(),</b> <b>llapi_layout_get_by_path()</b> and <b>llapi_layout_get_by_xattr()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.7.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_layout_file_open</b>(3), <b>llapi_layout_ost_index_reset</b>(3), <b>llapi_path2fid</b>(3), <b>llapi_layout</b>(7), <b>lustreapi</b>(7)</p>
