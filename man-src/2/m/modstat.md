---
title: "modstat(2)"
name: "modstat"
section: "2"
letter: "m"
url: "/docs/linux/man/2-modstat/"
description: "modstat – get status of kernel module"
---

<p><code>modstat</code> – get status of kernel module</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/module.h&gt;
int
modstat(int modid, struct module_stat *stat);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>modstat</code>() system call writes the info for the kernel module referred to by <var>modid</var> into <var>stat</var>.</p> <pre>struct module_stat {
	int         version;        /* set to sizeof(module_stat) */
	char        name[MAXMODNAME];
	int         refs;
	int         id;
	modspecific_t data;
};
typedef union modspecific {
	int         intval;
	u_int       uintval;
	long        longval;
	u_long      ulongval;
} modspecific_t;</pre> <dl> 
<dt>version</dt> 
<dd>This field is set to the size of the structure mentioned above by the code calling <code>modstat</code>(), and not <code>modstat</code>() itself.</dd> 
<dt>name</dt> 
<dd>The name of the module referred to by <var>modid</var>.</dd> 
<dt>refs</dt> 
<dd>The number of modules referenced by <var>modid</var>.</dd> 
<dt>id</dt> 
<dd>The id of the module specified in <var>modid</var>.</dd> 
<dt>data</dt> 
<dd>Module specific data.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>The <code>modstat</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The information for the module referred to by <var>modid</var> is filled into the structure pointed to by <var>stat</var> unless:</p>
<dl> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The module was not found (probably not loaded).</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The version specified in the <var>version</var> field of stat is not the proper version. You would need to rebuild world, the kernel, or your application, if this error occurs, given that you did properly fill in the <var>version</var> field.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>There was a problem copying one, some, or all of the fields into <var>stat</var> in the copyout(9) function.</dd>
</dl> <h2>SEE ALSO</h2>
<p>kldfind(2), kldfirstmod(2), kldload(2), kldnext(2), kldstat(2), kldsym(2), kldunload(2), modfind(2), modfnext(2), modnext(2), kld(4), kldstat(8)</p> <h2>HISTORY</h2>
<p>The <code>kld</code> interface first appeared in FreeBSD 3.0.</p>
