---
title: "fstatat(3)"
name: "fstatat"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fstatat/"
description: "fstatat, lstat, stat – get file status"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>fstatat, lstat, stat – get file status</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;
#include &lt;sys/stat.h&gt;
int fstatat(int fd, const char *restrict path,
    struct stat *restrict buf, int flag);
int lstat(const char *restrict path, struct stat *restrict buf);
int stat(const char *restrict path, struct stat *restrict buf);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>stat</i>() function shall obtain information about the named file and write it to the area pointed to by the <i>buf</i> argument. The <i>path</i> argument points to a pathname naming a file. Read, write, or execute permission of the named file is not required. An implementation that provides additional or alternate file access control mechanisms may, under implementation-defined conditions, cause <i>stat</i>() to fail. In particular, the system may deny the existence of the file specified by <i>path</i>.</p>
<p>If the named file is a symbolic link, the <i>stat</i>() function shall continue pathname resolution using the contents of the symbolic link, and shall return information pertaining to the resulting file if the file exists.</p>
<p>The <i>buf</i> argument is a pointer to a <b>stat</b> structure, as defined in the <i>&lt;sys/stat.h&gt;</i> header, into which information is placed concerning the file.</p>
<p>The <i>stat</i>() function shall update any time-related fields (as described in the Base Definitions volume of POSIX.1‐2017, <i>Section 4.9</i>, <i>File Times Update</i>), before writing into the <b>stat</b> structure.</p>
<p>If the named file is a shared memory object, the implementation shall update in the <b>stat</b> structure pointed to by the <i>buf</i> argument the <i>st_uid</i>, <i>st_gid</i>, <i>st_size</i>, and <i>st_mode</i> fields, and only the S_IRUSR, S_IWUSR, S_IRGRP, S_IWGRP, S_IROTH, and S_IWOTH file permission bits need be valid. The implementation may update other fields and flags.</p>
<p>If the named file is a typed memory object, the implementation shall update in the <b>stat</b> structure pointed to by the <i>buf</i> argument the <i>st_uid</i>, <i>st_gid</i>, <i>st_size</i>, and <i>st_mode</i> fields, and only the S_IRUSR, S_IWUSR, S_IRGRP, S_IWGRP, S_IROTH, and S_IWOTH file permission bits need be valid. The implementation may update other fields and flags.</p>
<p>For all other file types defined in this volume of POSIX.1‐2017, the structure members <i>st_mode</i>, <i>st_ino</i>, <i>st_dev</i>, <i>st_uid</i>, <i>st_gid</i>, <i>st_atim</i>, <i>st_ctim</i>, and <i>st_mtim</i> shall have meaningful values and the value of the member <i>st_nlink</i> shall be set to the number of links to the file.</p>
<p>The <i>lstat</i>() function shall be equivalent to <i>stat</i>(), except when <i>path</i> refers to a symbolic link. In that case <i>lstat</i>() shall return information about the link, while <i>stat</i>() shall return information about the file the link references.</p>
<p>For symbolic links, the <i>st_mode</i> member shall contain meaningful information when used with the file type macros. The file mode bits in <i>st_mode</i> are unspecified. The structure members <i>st_ino</i>, <i>st_dev</i>, <i>st_uid</i>, <i>st_gid</i>, <i>st_atim</i>, <i>st_ctim</i>, and <i>st_mtim</i> shall have meaningful values and the value of the <i>st_nlink</i> member shall be set to the number of (hard) links to the symbolic link. The value of the <i>st_size</i> member shall be set to the length of the pathname contained in the symbolic link not including any terminating null byte.</p>
<p>The <i>fstatat</i>() function shall be equivalent to the <i>stat</i>() or <i>lstat</i>() function, depending on the value of <i>flag</i> (see below), except in the case where <i>path</i> specifies a relative path. In this case the status shall be retrieved from a file relative to the directory associated with the file descriptor <i>fd</i> instead of the current working directory. If the access mode of the open file description associated with the file descriptor is not O_SEARCH, the function shall check whether directory searches are permitted using the current permissions of the directory underlying the file descriptor. If the access mode is O_SEARCH, the function shall not perform the check.</p>
<p>Values for <i>flag</i> are constructed by a bitwise-inclusive OR of flags from the following list, defined in <i>&lt;fcntl.h&gt;</i>:</p>
<dl> 
<dt>AT_SYMLINK_NOFOLLOW</dt> 
<dd>If <i>path</i> names a symbolic link, the status of the symbolic link is returned.</dd>
</dl>
<p>If <i>fstatat</i>() is passed the special value AT_FDCWD in the <i>fd</i> parameter, the current working directory shall be used and the behavior shall be identical to a call to <i>stat</i>() or <i>lstat</i>() respectively, depending on whether or not the AT_SYMLINK_NOFOLLOW bit is set in <i>flag</i>.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions shall return 0. Otherwise, these functions shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>These functions shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission is denied for a component of the path prefix.</dd> 
<dt><b>EIO</b></dt> 
<dd>An error occurred while reading from the file system.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>A loop exists in symbolic links encountered during resolution of the <i>path</i> argument.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a component of a pathname is longer than {NAME_MAX}.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A component of <i>path</i> does not name an existing file or <i>path</i> is an empty string.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of the path prefix names an existing file that is neither a directory nor a symbolic link to a directory, or the <i>path</i> argument contains at least one non-&lt;slash&gt; character and ends with one or more trailing &lt;slash&gt; characters and the last pathname component names an existing file that is neither a directory nor a symbolic link to a directory.</dd> 
<dt><b>EOVERFLOW</b></dt> 
<dd>The file size in bytes or the number of blocks allocated to the file or the file serial number cannot be represented correctly in the structure pointed to by <i>buf</i>.</dd>
</dl>
<p>The <i>fstatat</i>() function shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The access mode of the open file description associated with <i>fd</i> is not O_SEARCH and the permissions of the directory underlying <i>fd</i> do not permit directory searches.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The <i>path</i> argument does not specify an absolute path and the <i>fd</i> argument is neither AT_FDCWD nor a valid file descriptor open for reading or searching.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>The <i>path</i> argument is not an absolute path and <i>fd</i> is a file descriptor associated with a non-directory file.</dd>
</dl>
<p>These functions may fail if:</p>
<dl> 
<dt><b>ELOOP</b></dt> 
<dd>More than {SYMLOOP_MAX} symbolic links were encountered during resolution of the <i>path</i> argument.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a pathname exceeds {PATH_MAX}, or pathname resolution of a symbolic link produced an intermediate result with a length that exceeds {PATH_MAX}.</dd> 
<dt><b>EOVERFLOW</b></dt> 
<dd>A value to be stored would overflow one of the members of the <b>stat</b> structure.</dd>
</dl>
<p>The <i>fstatat</i>() function may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value of the <i>flag</i> argument is not valid.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Obtaining File Status Information</h3>
<p>The following example shows how to obtain file status information for a file named <b>/home/cnd/mod1</b>. The structure variable <i>buffer</i> is defined for the <b>stat</b> structure.</p>
 <pre>#include &lt;sys/types.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;fcntl.h&gt;</pre>
<pre>struct stat buffer;
int         status;
...
status = stat(&quot;/home/cnd/mod1&quot;, &amp;buffer);</pre> <h3>Getting Directory Information</h3>
<p>The following example fragment gets status information for each entry in a directory. The call to the <i>stat</i>() function stores file information in the <b>stat</b> structure pointed to by <i>statbuf</i>. The lines that follow the <i>stat</i>() call format the fields in the <b>stat</b> structure for presentation to the user of the program.</p>
 <pre>#include &lt;sys/types.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;dirent.h&gt;
#include &lt;pwd.h&gt;
#include &lt;grp.h&gt;
#include &lt;time.h&gt;
#include &lt;locale.h&gt;
#include &lt;langinfo.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdint.h&gt;</pre>
<pre>struct dirent  *dp;
struct stat     statbuf;
struct passwd  *pwd;
struct group   *grp;
struct tm      *tm;
char            datestring[256];
...
/* Loop through directory entries. */
while ((dp = readdir(dir)) != NULL) {</pre>
<pre>    /* Get entry's information. */
    if (stat(dp-&gt;d_name, &amp;statbuf) == -1)
        continue;</pre>
<pre>    /* Print out type, permissions, and number of links. */
    printf(&quot;%10.10s&quot;, sperm (statbuf.st_mode));
    printf(&quot;%4d&quot;, statbuf.st_nlink);</pre>
<pre>    /* Print out owner's name if it is found using getpwuid(). */
    if ((pwd = getpwuid(statbuf.st_uid)) != NULL)
        printf(&quot; %-8.8s&quot;, pwd-&gt;pw_name);
    else
        printf(&quot; %-8d&quot;, statbuf.st_uid);</pre>
<pre>    /* Print out group name if it is found using getgrgid(). */
    if ((grp = getgrgid(statbuf.st_gid)) != NULL)
        printf(&quot; %-8.8s&quot;, grp-&gt;gr_name);
    else
        printf(&quot; %-8d&quot;, statbuf.st_gid);</pre>
<pre>    /* Print size of file. */
    printf(&quot; %9jd&quot;, (intmax_t)statbuf.st_size);</pre>
<pre>    tm = localtime(&amp;statbuf.st_mtime);</pre>
<pre>    /* Get localized date string. */
    strftime(datestring, sizeof(datestring), nl_langinfo(D_T_FMT), tm);</pre>
<pre>    printf(&quot; %s %s\n&quot;, datestring, dp-&gt;d_name);
}</pre> <h3>Obtaining Symbolic Link Status Information</h3>
<p>The following example shows how to obtain status information for a symbolic link named <b>/modules/pass1</b>. The structure variable <i>buffer</i> is defined for the <b>stat</b> structure. If the <i>path</i> argument specified the pathname for the file pointed to by the symbolic link (<b>/home/cnd/mod1</b>), the results of calling the function would be the same as those returned by a call to the <i>stat</i>() function.</p>
 <pre>#include &lt;sys/stat.h&gt;</pre>
<pre>struct stat buffer;
int status;
...
status = lstat(&quot;/modules/pass1&quot;, &amp;buffer);</pre> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The intent of the paragraph describing ``additional or alternate file access control mechanisms'' is to allow a secure implementation where a process with a label that does not dominate the file's label cannot perform a <i>stat</i>() function. This is not related to read permission; a process with a label that dominates the file's label does not need read permission. An implementation that supports write-up operations could fail <i>fstat</i>() function calls even though it has a valid file descriptor open for writing.</p>
<p>The purpose of the <i>fstatat</i>() function is to obtain the status of files in directories other than the current working directory without exposure to race conditions. Any part of the path of a file could be changed in parallel to a call to <i>stat</i>(), resulting in unspecified behavior. By opening a file descriptor for the target directory and using the <i>fstatat</i>() function it can be guaranteed that the file for which status is returned is located relative to the desired directory.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>access</i>()</i>, <i><i>chmod</i>()</i>, <i><i>fdopendir</i>()</i>, <i><i>fstat</i>()</i>, <i><i>mknod</i>()</i>, <i><i>readlink</i>()</i>, <i><i>symlink</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 4.9</i>, <i>File Times Update</i>, <i><b>&lt;fcntl.h&gt;</b></i>, <i><b>&lt;sys_stat.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
