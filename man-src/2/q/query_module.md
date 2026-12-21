---

title: "query_module(2)"
name: "query_module"
section: "2"
letter: "q"
url: "/docs/linux/man/2-query_module/"
description: "query_module – query the kernel for various bits pertaining to modules"
---

<p>query_module – query the kernel for various bits pertaining to modules</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/module.h&gt;
[[deprecated]] int query_module(size_t bufsize;
                                const char *name, int which,
                                void buf[bufsize], size_t bufsize,
                                size_t *ret);</code></pre><h2>DESCRIPTION</h2>
<p><i>Note</i>: This system call is present only before Linux 2.6.</p>
<p><b>query_module</b>() requests information from the kernel about loadable modules. The returned information is placed in the buffer pointed to by <i>buf</i>. The caller must specify the size of <i>buf</i> in <i>bufsize</i>. The precise nature and format of the returned information depend on the operation specified by <i>which</i>. Some operations require <i>name</i> to identify a currently loaded module, some allow <i>name</i> to be NULL, indicating the kernel proper.</p>
<p>The following values can be specified for <i>which</i>:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Returns success, if the kernel supports <b>query_module</b>(). Used to probe for availability of the system call.</dd> 
<dt><b>QM_MODULES</b></dt> 
<dd>Returns the names of all loaded modules. The returned buffer consists of a sequence of null-terminated strings; <i>ret</i> is set to the number of modules.</dd> 
<dt><b>QM_DEPS</b></dt> 
<dd>Returns the names of all modules used by the indicated module. The returned buffer consists of a sequence of null-terminated strings; <i>ret</i> is set to the number of modules.</dd> 
<dt><b>QM_REFS</b></dt> 
<dd>Returns the names of all modules using the indicated module. This is the inverse of <b>QM_DEPS</b>. The returned buffer consists of a sequence of null-terminated strings; <i>ret</i> is set to the number of modules.</dd> 
<dt><b>QM_SYMBOLS</b></dt> 
<dd>Returns the symbols and values exported by the kernel or the indicated module. The returned buffer is an array of structures of the following form</dd>
<dd><pre>struct module_symbol {
    unsigned long value;
    unsigned long name;
};
    </pre> </dd> 
 
<dd>followed by null-terminated strings. The value of <i>name</i> is the character offset of the string relative to the start of <i>buf</i>; <i>ret</i> is set to the number of symbols.</dd></dl>
<dl> 
<dt><b>QM_INFO</b></dt> 
<dd>Returns miscellaneous information about the indicated module. The output buffer format is:</dd>
<dd><pre>struct module_info {
    unsigned long address;
    unsigned long size;
    unsigned long flags;
};
    </pre> </dd> 
 
<dd>where <i>address</i> is the kernel address at which the module resides, <i>size</i> is the size of the module in bytes, and <i>flags</i> is a mask of <b>MOD_RUNNING</b>, <b>MOD_AUTOCLEAN</b>, and so on, that indicates the current status of the module (see the Linux kernel source file <i>include/linux/module.h</i>). <i>ret</i> is set to the size of the <i>module_info</i> structure.</dd></dl> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>At least one of <i>name</i>, <i>buf</i>, or <i>ret</i> was outside the program's accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid <i>which</i>; or <i>name</i> is NULL (indicating &quot;the kernel&quot;), but this is not permitted with the specified value of <i>which</i>.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>No module by that <i>name</i> exists.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>The buffer size provided was too small. <i>ret</i> is set to the minimum size needed.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd><b>query_module</b>() is not supported in this version of the kernel (e.g., Linux 2.6 or later).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>VERSIONS</h2>
<p>Removed in Linux 2.6.</p>
<p>Some of the information that was formerly available via <b>query_module</b>() can be obtained from <i>/proc/modules</i>, <i>/proc/kallsyms</i>, and the files under the directory <i>/sys/module</i>.</p>
<p>The <b>query_module</b>() system call is not supported by glibc. No declaration is provided in glibc headers, but, through a quirk of history, glibc does export an ABI for this system call. Therefore, in order to employ this system call, it is sufficient to manually declare the interface in your code; alternatively, you can invoke the system call using <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-create_module/">create_module</a></b>(2), <b><a href="/docs/linux/man/2-delete_module/">delete_module</a></b>(2), <b><a href="/docs/linux/man/2-get_kernel_syms/">get_kernel_syms</a></b>(2), <b><a href="/docs/linux/man/2-init_module/">init_module</a></b>(2), <b><a href="/docs/linux/man/8-lsmod/">lsmod</a></b>(8), <b><a href="/docs/linux/man/8-modinfo/">modinfo</a></b>(8)</p>
