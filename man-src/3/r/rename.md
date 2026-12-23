---
title: "rename(3)"
name: "rename"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rename/"
description: "rename, renameat – rename file"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>rename, renameat – rename file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
int rename(const char *old, const char *new);
#include &lt;fcntl.h&gt;
int renameat(int oldfd, const char *old, int newfd,
    const char *new);</code></pre><h2>DESCRIPTION</h2>
<p>For <i>rename</i>(): The functionality described on this reference page is aligned with the ISO C standard. Any conflict between the requirements described here and the ISO C standard is unintentional. This volume of POSIX.1‐2017 defers to the ISO C standard.</p>
<p>The <i>rename</i>() function shall change the name of a file. The <i>old</i> argument points to the pathname of the file to be renamed. The <i>new</i> argument points to the new pathname of the file. If the <i>new</i> argument does not resolve to an existing directory entry for a file of type directory and the <i>new</i> argument contains at least one non-&lt;slash&gt; character and ends with one or more trailing &lt;slash&gt; characters after all symbolic links have been processed, <i>rename</i>() shall fail.</p>
<p>If either the <i>old</i> or <i>new</i> argument names a symbolic link, <i>rename</i>() shall operate on the symbolic link itself, and shall not resolve the last component of the argument. If the <i>old</i> argument and the <i>new</i> argument resolve to either the same existing directory entry or different directory entries for the same existing file, <i>rename</i>() shall return successfully and perform no other action.</p>
<p>If the <i>old</i> argument points to the pathname of a file that is not a directory, the <i>new</i> argument shall not point to the pathname of a directory. If the link named by the <i>new</i> argument exists, it shall be removed and <i>old</i> renamed to <i>new</i>. In this case, a link named <i>new</i> shall remain visible to other threads throughout the renaming operation and refer either to the file referred to by <i>new</i> or <i>old</i> before the operation began. Write access permission is required for both the directory containing <i>old</i> and the directory containing <i>new</i>.</p>
<p>If the <i>old</i> argument points to the pathname of a directory, the <i>new</i> argument shall not point to the pathname of a file that is not a directory. If the directory named by the <i>new</i> argument exists, it shall be removed and <i>old</i> renamed to <i>new</i>. In this case, a link named <i>new</i> shall exist throughout the renaming operation and shall refer either to the directory referred to by <i>new</i> or <i>old</i> before the operation began. If <i>new</i> names an existing directory, it shall be required to be an empty directory.</p>
<p>If either <i>pathname</i> argument refers to a path whose final component is either dot or dot-dot, <i>rename</i>() shall fail.</p>
<p>If the <i>old</i> argument points to a pathname of a symbolic link, the symbolic link shall be renamed. If the <i>new</i> argument points to a pathname of a symbolic link, the symbolic link shall be removed.</p>
<p>The <i>old</i> pathname shall not name an ancestor directory of the <i>new</i> pathname. Write access permission is required for the directory containing <i>old</i> and the directory containing <i>new</i>. If the <i>old</i> argument points to the pathname of a directory, write access permission may be required for the directory named by <i>old</i>, and, if it exists, the directory named by <i>new</i>.</p>
<p>If the link named by the <i>new</i> argument exists and the file's link count becomes 0 when it is removed and no process has the file open, the space occupied by the file shall be freed and the file shall no longer be accessible. If one or more processes have the file open when the last link is removed, the link shall be removed before <i>rename</i>() returns, but the removal of the file contents shall be postponed until all references to the file are closed.</p>
<p>Upon successful completion, <i>rename</i>() shall mark for update the last data modification and last file status change timestamps of the parent directory of each file.</p>
<p>If the <i>rename</i>() function fails for any reason other than <b>[EIO]</b>, any file named by <i>new</i> shall be unaffected.</p>
<p>The <i>renameat</i>() function shall be equivalent to the <i>rename</i>() function except in the case where either <i>old</i> or <i>new</i> specifies a relative path. If <i>old</i> is a relative path, the file to be renamed is located relative to the directory associated with the file descriptor <i>oldfd</i> instead of the current working directory. If <i>new</i> is a relative path, the same happens only relative to the directory associated with <i>newfd</i>. If the access mode of the open file description associated with the file descriptor is not O_SEARCH, the function shall check whether directory searches are permitted using the current permissions of the directory underlying the file descriptor. If the access mode is O_SEARCH, the function shall not perform the check.</p>
<p>If <i>renameat</i>() is passed the special value AT_FDCWD in the <i>oldfd</i> or <i>newfd</i> parameter, the current working directory shall be used in the determination of the file for the respective <i>path</i> parameter.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the <i>rename</i>() function shall return 0. Otherwise, it shall return -1, <i>errno</i> shall be set to indicate the error, and neither the file named by <i>old</i> nor the file named by <i>new</i> shall be changed or created.</p>
<p>Upon successful completion, the <i>renameat</i>() function shall return 0. Otherwise, it shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>rename</i>() and <i>renameat</i>() functions shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>A component of either path prefix denies search permission; or one of the directories containing <i>old</i> or <i>new</i> denies write permissions; or, write permission is required and is denied for a directory pointed to by the <i>old</i> or <i>new</i> arguments.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>The directory named by <i>old</i> or <i>new</i> is currently in use by the system or another process, and the implementation considers this an error.</dd>
</dl>
<dl> 
<dt>[EEXIST] or [ENOTEMPTY]</dt> 
<dd>The link named by <i>new</i> is a directory that is not an empty directory.</dd>
</dl>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>old</i> pathname names an ancestor directory of the <i>new</i> pathname, or either pathname argument contains a final component that is dot or dot-dot.</dd> 
<dt><b>EIO</b></dt> 
<dd>A physical I/O error has occurred.</dd> 
<dt><b>EISDIR</b></dt> 
<dd>The <i>new</i> argument points to a directory and the <i>old</i> argument points to a file that is not a directory.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>A loop exists in symbolic links encountered during resolution of the <i>path</i> argument.</dd> 
<dt><b>EMLINK</b></dt> 
<dd>The file named by <i>old</i> is a directory, and the link count of the parent directory of <i>new</i> would exceed {LINK_MAX}.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a component of a pathname is longer than {NAME_MAX}.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The link named by <i>old</i> does not name an existing file, a component of the path prefix of <i>new</i> does not exist, or either <i>old</i> or <i>new</i> points to an empty string.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>The directory that would contain <i>new</i> cannot be extended.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of either path prefix names an existing file that is neither a directory nor a symbolic link to a directory; or the <i>old</i> argument names a directory and the <i>new</i> argument names a non-directory file; or the <i>old</i> argument contains at least one non-&lt;slash&gt; character and ends with one or more trailing &lt;slash&gt; characters and the last pathname component names an existing file that is neither a directory nor a symbolic link to a directory; or the <i>old</i> argument names an existing non-directory file and the <i>new</i> argument names a nonexistent file, contains at least one non-&lt;slash&gt; character, and ends with one or more trailing &lt;slash&gt; characters; or the <i>new</i> argument names an existing non-directory file, contains at least one non-&lt;slash&gt; character, and ends with one or more trailing &lt;slash&gt; characters.</dd> 
<dt><b>EPERM</b> or <b>EACCES</b></dt> 
<dd>The S_ISVTX flag is set on the directory containing the file referred to by <i>old</i> and the process does not satisfy the criteria specified in the Base Definitions volume of POSIX.1‐2017, <i>Section 4.3</i>, <i>Directory Protection</i> with respect to <i>old</i>; or <i>new</i> refers to an existing file, the S_ISVTX flag is set on the directory containing this file, and the process does not satisfy the criteria specified in the Base Definitions volume of POSIX.1‐2017, <i>Section 4.3</i>, <i>Directory Protection</i> with respect to this file.</dd> 
<dt><b>EROFS</b></dt> 
<dd>The requested operation requires writing in a directory on a read-only file system.</dd> 
<dt><b>EXDEV</b></dt> 
<dd>The links named by <i>new</i> and <i>old</i> are on different file systems and the implementation does not support links between file systems.</dd>
</dl>
<p>In addition, the <i>renameat</i>() function shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The access mode of the open file description associated with <i>oldfd</i> or <i>newfd</i> is not O_SEARCH and the permissions of the directory underlying <i>oldfd</i> or <i>newfd</i>, respectively, do not permit directory searches.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The <i>old</i> argument does not specify an absolute path and the <i>oldfd</i> argument is neither AT_FDCWD nor a valid file descriptor open for reading or searching, or the <i>new</i> argument does not specify an absolute path and the <i>newfd</i> argument is neither AT_FDCWD nor a valid file descriptor open for reading or searching.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>The <i>old</i> or <i>new</i> argument is not an absolute path and <i>oldfd</i> or <i>newfd</i>, respectively, is a file descriptor associated with a non-directory file.</dd>
</dl>
<p>The <i>rename</i>() and <i>renameat</i>() functions may fail if:</p>
<dl> 
<dt><b>EBUSY</b></dt> 
<dd>The file named by the <i>old</i> or <i>new</i> arguments is a named STREAM.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>More than {SYMLOOP_MAX} symbolic links were encountered during resolution of the <i>path</i> argument.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a pathname exceeds {PATH_MAX}, or pathname resolution of a symbolic link produced an intermediate result with a length that exceeds {PATH_MAX}.</dd> 
<dt><b>ETXTBSY</b></dt> 
<dd>The file named by <i>new</i> exists and is the last directory entry to a pure procedure (shared text) file that is being executed.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Renaming a File</h3>
<p>The following example shows how to rename a file named <b>/home/cnd/mod1</b> to <b>/home/cnd/mod2</b>.</p>
 <pre>#include &lt;stdio.h&gt;</pre>
<pre>int status;
...
status = rename(&quot;/home/cnd/mod1&quot;, &quot;/home/cnd/mod2&quot;);</pre> <h2>APPLICATION USAGE</h2>
<p>Some implementations mark for update the last file status change timestamp of renamed files and some do not. Applications which make use of the last file status change timestamp may behave differently with respect to renamed files unless they are designed to allow for either behavior.</p> <h2>RATIONALE</h2>
<p>This <i>rename</i>() function is equivalent for regular files to that defined by the ISO C standard. Its inclusion here expands that definition to include actions on directories and specifies behavior when the <i>new</i> parameter names a file that already exists. That specification requires that the action of the function be atomic.</p>
<p>One of the reasons for introducing this function was to have a means of renaming directories while permitting implementations to prohibit the use of <i>link</i>() and <i>unlink</i>() with directories, thus constraining links to directories to those made by <i>mkdir</i>().</p>
<p>The specification that if <i>old</i> and <i>new</i> refer to the same file is intended to guarantee that:</p>
 <pre>rename(&quot;x&quot;, &quot;x&quot;);</pre> <p>does not remove the file.</p>
<p>Renaming dot or dot-dot is prohibited in order to prevent cyclical file system paths.</p>
<p>See also the descriptions of <b>[ENOTEMPTY]</b> and <b>[ENAMETOOLONG]</b> in <i>rmdir</i>() and <b>[EBUSY]</b> in <i>unlink</i>(). For a discussion of <b>[EXDEV]</b>, see <i>link</i>().</p>
<p>The purpose of the <i>renameat</i>() function is to rename files in directories other than the current working directory without exposure to race conditions. Any part of the path of a file could be changed in parallel to a call to <i>rename</i>(), resulting in unspecified behavior. By opening file descriptors for the source and target directories and using the <i>renameat</i>() function it can be guaranteed that that renamed file is located correctly and the resulting file is in the desired directory.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>link</i>()</i>, <i><i>rmdir</i>()</i>, <i><i>symlink</i>()</i>, <i><i>unlink</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 4.3</i>, <i>Directory Protection</i>, <i><b>&lt;fcntl.h&gt;</b></i>, <i><b>&lt;stdio.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
