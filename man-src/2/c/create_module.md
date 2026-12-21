---

title: "create_module(2)"
name: "create_module"
section: "2"
letter: "c"
url: "/docs/linux/man/2-create_module/"
description: "create_module – create a loadable module entry"
---

<p>create_module – create a loadable module entry</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/module.h&gt;
[[deprecated]] caddr_t create_module(const char *name, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p><i>Note</i>: This system call is present only before Linux 2.6.</p>
<p><b>create_module</b>() attempts to create a loadable module entry and reserve the kernel memory that will be needed to hold the module. This system call requires privilege.</p> <h2>RETURN VALUE</h2>
<p>On success, returns the kernel address at which the module will reside. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EEXIST</b></dt> 
<dd>A module by that name already exists.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>name</i> is outside the program's accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The requested size is too small even for the module header information.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The kernel could not allocate a contiguous block of memory large enough for the module.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd><b>create_module</b>() is not supported in this version of the kernel (e.g., Linux 2.6 or later).</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller was not privileged (did not have the <b>CAP_SYS_MODULE</b> capability).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Removed in Linux 2.6.</p>
<p>This obsolete system call is not supported by glibc. No declaration is provided in glibc headers, but, through a quirk of history, glibc versions before glibc 2.23 did export an ABI for this system call. Therefore, in order to employ this system call, it was sufficient to manually declare the interface in your code; alternatively, you could invoke the system call using <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-delete_module/">delete_module</a></b>(2), <b><a href="/docs/linux/man/2-init_module/">init_module</a></b>(2), <b><a href="/docs/linux/man/2-query_module/">query_module</a></b>(2)</p>
