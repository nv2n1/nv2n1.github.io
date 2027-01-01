---
title: "kldstat(2)"
name: "kldstat"
section: "2"
letter: "k"
url: "/docs/linux/man/2-kldstat/"
description: "kldstat – get status of kld file"
---

<p><code>kldstat</code> – get status of kld file</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/linker.h&gt;
int
kldstat(int fileid, struct kld_file_stat *stat);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>kldstat</code>() system call writes the info for the file referred to by <var>fileid</var> into <var>stat</var>.</p> <pre>struct kld_file_stat {
	int         version;    /* set to sizeof(struct kld_file_stat) */
	char        name[MAXPATHLEN];
	int         refs;
	int         id;
	caddr_t     address;
	size_t      size;
	char        pathname[MAXPATHLEN];
};</pre> <dl> 
<dt>version</dt> 
<dd>This field is set to the size of the structure mentioned above by the code calling <code>kldstat</code>(), and not <code>kldstat</code>() itself.</dd> 
<dt>name</dt> 
<dd>The name of the file referred to by <var>fileid</var>.</dd> 
<dt>refs</dt> 
<dd>The number of modules referenced by <var>fileid</var>.</dd> 
<dt>id</dt> 
<dd>The id of the file specified in <var>fileid</var>.</dd> 
<dt>address</dt> 
<dd>The load address of the kld file.</dd> 
<dt>size</dt> 
<dd>The amount of memory in bytes allocated by the file.</dd> 
<dt>pathname</dt> 
<dd>The full name of the file referred to by <var>fileid</var>, including the path.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>The <code>kldstat</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The information for the file referred to by <var>fileid</var> is filled into the structure pointed to by <var>stat</var> unless:</p>
<dl> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The file was not found (probably not loaded).</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The version specified in the <var>version</var> field of stat is not the proper version. You would need to rebuild world, the kernel, or your application, if this error occurs, given that you did properly fill in the <var>version</var> field.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>There was a problem copying one, some, or all of the fields into <var>stat</var> in the copyout(9) function.</dd>
</dl> <h2>SEE ALSO</h2>
<p>kldfind(2), kldfirstmod(2), kldload(2), kldnext(2), kldsym(2), kldunload(2), modfind(2), modfnext(2), modnext(2), modstat(2), kld(4), kldstat(8)</p> <h2>HISTORY</h2>
<p>The <code>kld</code> interface first appeared in FreeBSD 3.0.</p> <h2>BUGS</h2>
<p>The pathname may not be accurate if the file system mounts have changed since the module was loaded, or if this function is called within a chrooted environment.</p>
