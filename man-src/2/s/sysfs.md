---

title: "sysfs(2)"
name: "sysfs"
section: "2"
letter: "s"
url: "/docs/linux/man/2-sysfs/"
description: "sysfs – get filesystem type information"
---

<p>sysfs – get filesystem type information</p> <h2>SYNOPSIS</h2>
<pre><code>[[deprecated]] int sysfs(int option, const char *fsname);
[[deprecated]] int sysfs(int option, unsigned int fs_index, char *buf);
[[deprecated]] int sysfs(int option);</code></pre><h2>DESCRIPTION</h2>
<p><b>Note</b>: if you are looking for information about the <b>sysfs</b> filesystem that is normally mounted at <i>/sys</i>, see <b><a href="/docs/linux/man/5-sysfs/">sysfs</a></b>(5).</p>
<p>The (obsolete) <b>sysfs</b>() system call returns information about the filesystem types currently present in the kernel. The specific form of the <b>sysfs</b>() call and the information returned depends on the <i>option</i> in effect:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>Translate the filesystem identifier string <i>fsname</i> into a filesystem type index.</dd> 
<dt><b>2</b></dt> 
<dd>Translate the filesystem type index <i>fs_index</i> into a null-terminated filesystem identifier string. This string will be written to the buffer pointed to by <i>buf</i>. Make sure that <i>buf</i> has enough space to accept the string.</dd> 
<dt><b>3</b></dt> 
<dd>Return the total number of filesystem types currently present in the kernel.</dd>
</dl>
<p>The numbering of the filesystem type indexes begins with zero.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sysfs</b>() returns the filesystem index for option <b>1</b>, zero for option <b>2</b>, and the number of currently configured filesystems for option <b>3</b>. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>Either <i>fsname</i> or <i>buf</i> is outside your accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>fsname</i> is not a valid filesystem type identifier; <i>fs_index</i> is out-of-bounds; <i>option</i> is invalid.</dd>
</dl> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>SVr4.</p>
<p>This System-V derived system call is obsolete; don't use it. On systems with <i>/proc</i>, the same information can be obtained via <i>/proc</i>; use that interface instead.</p> <h2>BUGS</h2>
<p>There is no libc or glibc support. There is no way to guess how large <i>buf</i> should be.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b><a href="/docs/linux/man/5-sysfs/">sysfs</a></b>(5)</p>
