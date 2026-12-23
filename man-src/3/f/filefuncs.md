---
title: "filefuncs(3)"
name: "filefuncs"
section: "3"
letter: "f"
url: "/docs/linux/man/3-filefuncs/"
description: "filefuncs – provide some file related functionality to gawk"
---

<p>filefuncs – provide some file related functionality to gawk</p> <h2>SYNOPSIS</h2>
<p>@load "filefuncs"</p><pre><code>result = chdir("/some/directory")
result = stat("/some/path", statdata [, follow])
flags = or(FTS_PHYSICAL, ...)
  
  result = fts(pathlist, flags, filedata)
result = statvfs("/some/path", fsdata)</code></pre><h2>DESCRIPTION</h2>
<p>The <i>filefuncs</i> extension adds several functions that provide access to file-related facilities.</p> <h3>chdir()</h3>
<p>The <b>chdir()</b> function is a direct hook to the <i><a href="/docs/linux/man/2-chdir/">chdir</a></i>(2) system call to change the current directory. It returns zero upon success or less than zero upon error. In the latter case it updates <b>ERRNO</b>.</p> <h3>stat()</h3>
<p>The <b>stat()</b> function provides a hook into the <i><a href="/docs/linux/man/2-stat/">stat</a></i>(2) system call. It returns zero upon success or less than zero upon error. In the latter case it updates <b>ERRNO</b>. By default, it uses <i><a href="/docs/linux/man/2-lstat/">lstat</a></i>(2). However, if passed a third argument, it uses <i><a href="/docs/linux/man/2-stat/">stat</a></i>(2), instead.</p>
<p>In all cases, it clears the <b>statdata</b> array. When the call is successful, <b>stat()</b> fills the <b>statdata</b> array with information retrieved from the filesystem, as follows:</p>
<dl> 
<dt><b>statdata[&quot;name&quot;]</b></dt> 
<dd>The name of the file, equal to the first argument passed to <b>stat()</b>.</dd> 
<dt><b>statdata[&quot;dev&quot;]</b></dt> 
<dd>Corresponds to the <i>st_dev</i> field in the <i>struct stat</i>.</dd> 
<dt><b>statdata[&quot;ino&quot;]</b></dt> 
<dd>Corresponds to the <i>st_ino</i> field in the <i>struct stat</i>.</dd> 
<dt><b>statdata[&quot;mode&quot;]</b></dt> 
<dd>Corresponds to the <i>st_mode</i> field in the <i>struct stat</i>.</dd> 
<dt><b>statdata[&quot;nlink&quot;]</b></dt> 
<dd>Corresponds to the <i>st_nlink</i> field in the <i>struct stat</i>.</dd> 
<dt><b>statdata[&quot;uid&quot;]</b></dt> 
<dd>Corresponds to the <i>st_uid</i> field in the <i>struct stat</i>.</dd> 
<dt><b>statdata[&quot;gid&quot;]</b></dt> 
<dd>Corresponds to the <i>st_gid</i> field in the <i>struct stat</i>.</dd> 
<dt><b>statdata[&quot;size&quot;]</b></dt> 
<dd>Corresponds to the <i>st_size</i> field in the <i>struct stat</i>.</dd> 
<dt><b>statdata[&quot;atime&quot;]</b></dt> 
<dd>Corresponds to the <i>st_atime</i> field in the <i>struct stat</i>.</dd> 
<dt><b>statdata[&quot;mtime&quot;]</b></dt> 
<dd>Corresponds to the <i>st_mtime</i> field in the <i>struct stat</i>.</dd> 
<dt><b>statdata[&quot;ctime&quot;]</b></dt> 
<dd>Corresponds to the <i>st_ctime</i> field in the <i>struct stat</i>.</dd> 
<dt><b>statdata[&quot;rdev&quot;]</b></dt> 
<dd>Corresponds to the <i>st_rdev</i> field in the <i>struct stat</i>. This element is only present for device files.</dd> 
<dt><b>statdata[&quot;major&quot;]</b></dt> 
<dd>Corresponds to the <i>st_major</i> field in the <i>struct stat</i>. This element is only present for device files.</dd> 
<dt><b>statdata[&quot;minor&quot;]</b></dt> 
<dd>Corresponds to the <i>st_minor</i> field in the <i>struct stat</i>. This element is only present for device files.</dd> 
<dt><b>statdata[&quot;blksize&quot;]</b></dt> 
<dd>Corresponds to the <i>st_blksize</i> field in the <i>struct stat</i>, if this field is present on your system. (It is present on all modern systems that we know of.)</dd> 
<dt><b>statdata[&quot;pmode&quot;]</b></dt> 
<dd>A human-readable version of the mode value, such as printed by <i><a href="/docs/linux/man/1-ls/">ls</a></i>(1). For example, <b>&quot;-rwxr-xr-x&quot;</b>.</dd> 
<dt><b>statdata[&quot;linkval&quot;]</b></dt> 
<dd>If the named file is a symbolic link, this element will exist and its value is the value of the symbolic link (where the symbolic link points to).</dd> 
<dt><b>statdata[&quot;type&quot;]</b></dt> 
<dd>The type of the file as a string. One of <b>&quot;file&quot;</b>, <b>&quot;blockdev&quot;</b>, <b>&quot;chardev&quot;</b>, <b>&quot;directory&quot;</b>, <b>&quot;socket&quot;</b>, <b>&quot;fifo&quot;</b>, <b>&quot;symlink&quot;</b>, <b>&quot;door&quot;</b>, or <b>&quot;unknown&quot;</b>. Not all systems support all file types.</dd>
</dl> <h3>fts()</h3>
<p>The <b>fts()</b> function provides a hook to the <i><a href="/docs/linux/man/3-fts/">fts</a></i>(3) set of routines for traversing file hierarchies. Instead of returning data about one file at a time in a stream, it fills in a multi-dimensional array with data about each file and directory encountered in the requested hierarchies.</p>
<p>The arguments are as follows:</p>
<dl> 
<dt><b>pathlist</b></dt> 
<dd>An array of filenames. The element values are used; the index values are ignored.</dd> 
<dt><b>flags</b></dt> 
<dd>This should be the bitwise OR of one or more of the following predefined flag values. At least one of <b>FTS_LOGICAL</b> or <b>FTS_PHYSICAL</b> must be provided; otherwise <b>fts()</b> returns an error value and sets <b>ERRNO</b>.</dd>
</dl> <dl> 
<dt><b>FTS_LOGICAL</b></dt> 
<dd>Do a ``logical'' file traversal, where the information returned for a symbolic link refers to the linked-to file, and not to the symbolic link itself. This flag is mutually exclusive with <b>FTS_PHYSICAL</b>.</dd> 
<dt><b>FTS_PHYSICAL</b></dt> 
<dd>Do a ``physical'' file traversal, where the information returned for a symbolic link refers to the symbolic link itself. This flag is mutually exclusive with <b>FTS_LOGICAL</b>.</dd> 
<dt><b>FTS_NOCHDIR</b></dt> 
<dd>As a performance optimization, the <i><a href="/docs/linux/man/3-fts/">fts</a></i>(3) routines change directory as they traverse a file hierarchy. This flag disables that optimization.</dd> 
<dt><b>FTS_COMFOLLOW</b></dt> 
<dd>Immediately follow a symbolic link named in <b>pathlist</b>, whether or not <b>FTS_LOGICAL</b> is set.</dd> 
<dt><b>FTS_SEEDOT</b></dt> 
<dd>By default, the <i><a href="/docs/linux/man/3-fts/">fts</a></i>(3) routines do not return entries for ``.'' and ``..''. This option causes entries for ``..'' to also be included. (The AWK extension always includes an entry for ``.'', see below.)</dd> 
<dt><b>FTS_XDEV</b></dt> 
<dd>During a traversal, do not cross onto a different mounted filesystem.</dd> 
<dt><b>FTS_SKIP</b></dt> 
<dd>When set, causes top level directories to not be descended into.</dd>
</dl> <dl> 
<dt><b>filedata</b></dt> 
<dd>The <b>filedata</b> array is first cleared. Then, <b>fts()</b> creates an element in <b>filedata</b> for every element in <b>pathlist</b>. The index is the name of the directory or file given in <b>pathlist</b>. The element for this index is itself an array. There are two cases.</dd>
</dl> <dl> 
<dt>The path is a file.</dt> 
<dd>In this case, the array contains two or three elements:</dd>
</dl> <dl> 
<dt><b>&quot;path&quot;</b></dt> 
<dd>The full path to this file, starting from the ``root'' that was given in the <b>pathlist</b> array.</dd> 
<dt><b>&quot;stat&quot;</b></dt> 
<dd>This element is itself an array, containing the same information as provided by the <b>stat()</b> function described earlier for its <b>statdata</b> argument. The element may not be present if <i><a href="/docs/linux/man/2-stat/">stat</a></i>(2) for the file failed.</dd> 
<dt><b>&quot;error&quot;</b></dt> 
<dd>If some kind of error was encountered, the array will also contain an element named <b>&quot;error&quot;</b>, which is a string describing the error.</dd>
</dl> <dl> 
<dt>The path is a directory.</dt> 
<dd>In this case, the array contains one element for each entry in the directory. If an entry is a file, that element is as for files, just described. If the entry is a directory, that element is (recursively), an array describing the subdirectory. If <b>FTS_SEEDOT</b> was provided in the flags, then there will also be an element named <b>&quot;..&quot;</b>. This element will be an array containing the data as provided by <b>stat()</b>. <p>In addition, there will be an element whose index is <b>&quot;.&quot;</b>. This element is an array containing the same two or three elements as for a file: <b>&quot;path&quot;</b>, <b>&quot;stat&quot;</b>, and <b>&quot;error&quot;</b>.</p> </dd>
</dl> <p>The <b>fts()</b> function returns 0 if there were no errors. Otherwise it returns -1.</p> <h3>statvfs()</h3>
<p>The <b>statvfs()</b> function provides a hook into the <i><a href="/docs/linux/man/2-statvfs/">statvfs</a></i>(2) system call on systems that supply this system call. It returns zero upon success or less than zero upon error. In the latter case it updates <b>ERRNO</b>.</p>
<p>When the call is successful, <b>statvfs()</b> fills the <b>fsdata</b> array with information retrieved about the filesystem, as follows:</p>
<dl> 
<dt><b>fsdata[&quot;bsize&quot;]</b></dt> 
<dd>Corresponds to the <b>bsize</b> member in the <i>struct statvfs</i>.</dd> 
<dt><b>fsdata[&quot;frsize&quot;]</b></dt> 
<dd>Corresponds to the <i>f_frsize</i> member in the <i>struct statvfs</i>.</dd> 
<dt><b>fsdata[&quot;blocks&quot;]</b></dt> 
<dd>Corresponds to the <i>f_blocks</i> member in the <i>struct statvfs</i>.</dd> 
<dt><b>fsdata[&quot;bfree&quot;]</b></dt> 
<dd>Corresponds to the <i>f_bfree</i> member in the <i>struct statvfs</i>.</dd> 
<dt><b>fsdata[&quot;bavail&quot;]</b></dt> 
<dd>Corresponds to the <i>f_bavail</i> member in the <i>struct statvfs</i>.</dd> 
<dt><b>fsdata[&quot;files&quot;]</b></dt> 
<dd>Corresponds to the <i>f_files</i> member in the <i>struct statvfs</i>.</dd> 
<dt><b>fsdata[&quot;ffree&quot;]</b></dt> 
<dd>Corresponds to the <i>f_ffree</i> member in the <i>struct statvfs</i>.</dd> 
<dt><b>fsdata[&quot;favail&quot;]</b></dt> 
<dd>Corresponds to the <i>f_favail</i> member in the <i>struct statvfs</i>.</dd> 
<dt><b>fsdata[&quot;fsid&quot;]</b></dt> 
<dd>Corresponds to the <i>f_fsid</i> member in the <i>struct statvfs</i>. This member is not available on all systems.</dd> 
<dt><b>fsdata[&quot;flag&quot;]</b></dt> 
<dd>Corresponds to the <i>f_flag</i> member in the <i>struct statvfs</i>.</dd> 
<dt><b>fsdata[&quot;namemax&quot;]</b></dt> 
<dd>Corresponds to the <i>f_namemax</i> member in the <i>struct statvfs</i>.</dd>
</dl> <h2>NOTES</h2>
<p>The AWK <b>fts()</b> extension does not exactly mimic the interface of the <i><a href="/docs/linux/man/3-fts/">fts</a></i>(3) routines, choosing instead to provide an interface that is based on associative arrays, which should be more comfortable to use from an AWK program. This includes the lack of a comparison function, since <i>gawk</i> already provides powerful array sorting facilities. While an <i>fts_read()</i>-like interface could have been provided, this felt less natural than simply creating a multi-dimensional array to represent the file hierarchy and its information.</p>
<p>Nothing prevents AWK code from changing the predefined <b>FTS_</b><i>xx</i> values, but doing so may cause strange results when the changed values are passed to <b>fts()</b>.</p> <h2>BUGS</h2>
<p>There are many more file-related functions for which AWK interfaces would be desirable.</p>
<p>It's not clear why I thought adding <b>FTS_SKIP</b> was a good idea.</p> <h2>EXAMPLE</h2>
<p>See <b>test/fts.awk</b> in the <i>gawk</i> distribution for an example.</p> <h2>SEE ALSO</h2>
<p><i>GAWK: Effective AWK Programming</i>, <i><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></i>(3am), <i>fork</i>(3am), <i>inplace</i>(3am), <i>ordchr</i>(3am), <i><a href="/docs/linux/man/3-readdir/">readdir</a></i>(3am), <i>readfile</i>(3am), <i>revoutput</i>(3am), <i>rwarray</i>(3am), <i><a href="/docs/linux/man/3-time/">time</a></i>(3am).</p>
<p><i><a href="/docs/linux/man/2-chdir/">chdir</a></i>(2), <i><a href="/docs/linux/man/3-fts/">fts</a></i>(3), <i><a href="/docs/linux/man/2-stat/">stat</a></i>(2), <i><a href="/docs/linux/man/2-statvfs/">statvfs</a></i>(2).</p> <h2>AUTHOR</h2>
<p>Arnold Robbins, <b>arnold@skeeve.com</b>.</p> <h2>COPYING PERMISSIONS</h2>
<p>Copyright © 2012, 2013, 2018, 2019, Free Software Foundation, Inc.</p>
<p>Permission is granted to make and distribute verbatim copies of this manual page provided the copyright notice and this permission notice are preserved on all copies.</p>
<p>Permission is granted to copy and distribute modified versions of this manual page under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.</p>
<p>Permission is granted to copy and distribute translations of this manual page into another language, under the above conditions for modified versions, except that this permission notice may be stated in a translation approved by the Foundation.</p>
