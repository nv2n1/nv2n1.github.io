---
title: "getparentpaths_by_handle(3)"
name: "getparentpaths_by_handle"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getparentpaths_by_handle/"
description: "getparentpaths_by_handle – file handle operations"
---

<p>path_to_handle, path_to_fshandle, fd_to_handle, handle_to_fshandle, open_by_handle, readlink_by_handle, attr_multi_by_handle, attr_list_by_handle, fssetdm_by_handle, free_handle, getparents_by_handle, getparentpaths_by_handle - file handle operations</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;sys/types.h&gt;</b> <br/> <b>#include &lt;xfs/handle.h&gt;</b></p>
<p><b>int path_to_handle(char *</b><i>path</i><b>, void **</b><i>hanp</i><b>, size_t *</b><i>hlen</i><b>);</b></p>
<p><b>int path_to_fshandle(char *</b><i>path</i><b>, void **</b><i>hanp</i><b>, size_t *</b><i>hlen</i><b>);</b></p>
<p><b>int fd_to_handle(int </b><i>fd</i><b>, void **</b><i>hanp</i><b>, size_t *</b><i>hlen</i><b>);</b></p>
<p><b>int handle_to_fshandle(void *</b><i>hanp</i><b>, size_t </b><i>hlen</i><b>, void **</b><i>fshanp</i><b>,</b> <b>size_t *</b><i>fshlen</i><b>);</b></p>
<p><b>int open_by_handle(void *</b><i>hanp</i><b>, size_t </b><i>hlen</i><b>, int </b><i>oflag</i><b>);</b></p>
<p><b>int readlink_by_handle(void *</b><i>hanp</i><b>, size_t </b><i>hlen</i><b>, void *</b><i>buf</i><b>,</b> <b>size_t </b><i>bs</i><b>);</b></p>
<p><b>int attr_multi_by_handle(void *</b><i>hanp</i><b>, size_t </b><i>hlen</i><b>, void *</b><i>buf</i><b>,</b> <b>int </b><i>rtrvcnt</i><b>, int </b><i>flags</i><b>);</b></p>
<p><b>int attr_list_by_handle(void *</b><i>hanp</i><b>, size_t </b><i>hlen</i><b>, char *</b><i>buf</i><b>,</b> <b>size_t </b><i>bufsiz</i><b>, int </b><i>flags</i><b>, struct attrlist_cursor *</b><i>cursor</i><b>);</b></p>
<p><b>int fssetdm_by_handle(void *</b><i>hanp</i><b>, size_t </b><i>hlen</i><b>, struct fsdmidata</b> <b>*</b><i>fssetdm</i><b>);</b></p>
<p><b>void free_handle(void *</b><i>hanp</i><b>, size_t </b><i>hlen</i><b>);</b></p>
<p><b>int getparents_by_handle(void *</b><i>hanp</i><b>, size_t </b><i>hlen</i><b>, parent_t *</b><i>buf</i><b>,</b> <b>size_t </b><i>bufsiz</i><b>, parent_cursor_t *</b><i>cursor</i><b>, unsigned int *</b><i>count</i><b>,</b> <b>unsigned int *</b><i>more</i><b>);</b></p>
<p><b>int getparentpaths_by_handle(void *</b><i>hanp</i><b>, size_t </b><i>hlen</i><b>, parent_t</b> <b>*</b><i>buf</i><b>, size_t </b><i>bufsiz</i><b>, parent_cursor_t *</b><i>cursor</i><b>, unsigned int </b> <b>*</b><i>count</i><b>, unsigned int *</b><i>more</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p>These functions provide a way to perform certain filesystem operations without using a file descriptor to access filesystem objects. They are intended for use by a limited set of system utilities such as backup programs. They are supported only by the XFS filesystem. Link with the <b>libhandle</b> library to access these functions.</p>
<p>A handle, <i>hanp</i>, uniquely identifies a filesystem object or an entire filesystem. There is one and only one handle per filesystem or filesystem object. Handles consist of some number of bytes. The size of a handle (i.e. the number of bytes comprising it) varies by the type of handle and may vary for different objects of the same type. The content of a handle is opaque to applications. Since handle sizes vary and their contents are opaque, handles are described by two quantities, a pointer (<i>hanp</i>) and a size (<i>hlen</i>). The size, <i>hlen</i>, indicates the number of bytes in the handle which are pointed to by the pointer.</p>
<p>The <b>path_to_handle</b>() function returns the handle for the object given by the <i>path</i> argument. If the final component of the path name is a symbolic link, the handle returned is that of the link itself.</p>
<p>The <b>path_to_fshandle</b>() function returns the handle for the filesystem in which the object given by the <i>path</i> argument resides.</p>
<p>The <b>fd_to_handle</b>() function returns the handle for the object referenced by the <i>fd</i> argument, which must be a valid file descriptor.</p>
<p>The <b>handle_to_fshandle</b>() function returns the handle for the filesystem in which the object referenced by the handle given by the <i>hanp</i> and <i>hlen</i> arguments resides.</p>
<p>The <b>open_by_handle</b>() function opens a file descriptor for the object referenced by a handle. It is analogous and identical to <b><a href="/docs/linux/man/2-open/">open</a></b>(2) with the exception of accepting handles instead of path names.</p>
<p>The <b>readlink_by_handle</b>() function returns the contents of a symbolic link referenced by a handle.</p>
<p>The <b>attr_multi_by_handle</b>() function manipulates multiple user attributes on a filesystem object. It is analogous and identical to <b><a href="/docs/linux/man/3-attr_multif/">attr_multif</a></b>(3) except that a handle is specified instead of a file descriptor.</p>
<p>The <b>attr_list_by_handle</b>() function returns the names of the user attributes of a filesystem object. It is analogous and identical to <b><a href="/docs/linux/man/3-attr_listf/">attr_listf</a></b>(3) except that a handle is specified instead of a file descriptor.</p>
<p>The <b>fssetdm_by_handle</b>() function sets the <b>di_dmevmask</b> and <b>di_dmstate</b> fields in an XFS on-disk inode. It is analogous to the <b>XFS_IOC_FSSETDM xfsctl</b>(3) command, except that a handle is specified instead of a file. This function is not supported on Linux.</p>
<p>The <b>free_handle</b>() function frees the storage allocated for handles returned by the following functions: <b>path_to_handle</b>(), <b>path_to_fshandle</b>(), <b>fd_to_handle</b>(), and <b>handle_to_fshandle</b>().</p>
<p>The <b>getparents_by_handle</b>() function returns an array of <b>parent_t</b> structures for each hardlink to the inode represented by the given handle. The parent structure encodes the parent inode number, generation number and the basename of the link. <b>This function is not operational on Linux.</b></p>
<p>The <b>getparentpaths_by_handle</b>() function is identical to the <b>getparents_by_handle</b>() function except that instead of returning the basename it returns the path of the link up to the mount point. <b>This function is also not operational on Linux.</b></p> <h2>RETURN VALUE</h2>
<p>The function <b>free_handle</b>() has no failure indication. The other functions return the value 0 to the calling process if they succeed; otherwise, they return the value -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission was denied for a component of <i>path</i>.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid and open file descriptor.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>An argument pointed to an invalid address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>path</i> is in a filesystem that does not support these functions.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many symbolic links were encountered in translating the path name.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>A component of <i>path</i> or the entire length of <i>path</i> exceeds filesystem limits.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A component of <i>path</i> does not exist.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not have sufficient privileges.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2), <b><a href="/docs/linux/man/3-attr_multi/">attr_multi</a></b>(3), <b><a href="/docs/linux/man/3-attr_list/">attr_list</a></b>(3), <b><a href="/docs/linux/man/3-xfsctl/">xfsctl</a></b>(3), <b><a href="/docs/linux/man/5-xfs/">xfs</a></b>(5).</p>
