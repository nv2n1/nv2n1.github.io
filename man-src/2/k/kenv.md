---
title: "kenv(2)"
name: "kenv"
section: "2"
letter: "k"
url: "/docs/linux/man/2-kenv/"
description: "kenv – kernel environment"
---

<p><code>kenv</code> – kernel environment</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kenv.h&gt;
int
kenv(int action, const char *name, char *value, int len);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>kenv</code>() system call manipulates kernel environment variables. It supports the well known userland actions of getting, setting and unsetting environment variables, as well as the ability to dump all of the entries in the kernel environment.</p>
<p>The <var>action</var> argument can be one of the following:</p>
<dl> 
<dt><code>KENV_GET</code></dt> 
<dd>Get the <var>value</var> of the variable with the given <var>name</var>. The size of the <var>value</var> buffer is given by <var>len</var>, which should be at least <code>KENV_MVALLEN</code> + 1 bytes to avoid truncation and to ensure NUL termination.</dd> 
<dt><code>KENV_SET</code></dt> 
<dd>Set or add a variable. The <var>name</var> and <var>value</var> are limited to <code>KENV_MNAMELEN</code> and <code>KENV_MVALLEN</code> characters, respectively (not including the NUL terminator.) The <var>len</var> argument indicates the length of the <var>value</var> and must include the NUL terminator. This option is only available to the superuser.</dd> 
<dt><code>KENV_UNSET</code></dt> 
<dd>Unset the variable with the given <var>name</var>. The <var>value</var> and <var>len</var> arguments are ignored. This option is only available to the superuser.</dd> 
<dt><code>KENV_DUMP</code></dt> 
<dd>Dump as much of the kernel environment as will fit in <var>value</var>, whose size is given in <var>len</var>. If <var>value</var> is <code>NULL</code>, <code>kenv</code>() will return the number of bytes required to copy out the entire environment. The <var>name</var> is ignored.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>The <code>kenv</code>() system call returns 0 if successful in the case of <code>KENV_SET</code> and <code>KENV_UNSET</code>, and the number of bytes copied into <var>value</var> in the case of <code>KENV_DUMP</code> and <code>KENV_GET</code>. If an error occurs, a value of -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>kenv</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>action</var> argument is not a valid option, or the length of the <var>value</var> is less than 1 for a <code>KENV_SET</code>.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>No value could be found for <var>name</var> for a <code>KENV_GET</code> or <code>KENV_UNSET</code>.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>A user other than the superuser attempted to set or unset a kernel environment variable.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>A bad address was encountered while attempting to copy in user arguments or copy out value(s).</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>The <var>name</var> or the <var>value</var> is longer than <code>KENV_MNAMELEN</code> or <code>KENV_MVALLEN</code> characters, respectively, or <var>len</var> did not include the NUL terminator for a <code>KENV_SET</code>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>kenv(1)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Chad David &lt;<a href="mailto:davidc@FreeBSD.org">davidc@FreeBSD.org</a>&gt;.</p>
<p>The <code>kenv</code>() system call was written by Maxime Henrion &lt;<a href="mailto:mux@FreeBSD.org">mux@FreeBSD.org</a>&gt;.</p>
