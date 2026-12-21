---

title: "delete_module(2)"
name: "delete_module"
section: "2"
letter: "d"
url: "/docs/linux/man/2-delete_module/"
description: "delete_module – unload a kernel module"
---

<p>delete_module – unload a kernel module</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;            /* Definition of O_* constants */
#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_delete_module, const char *name, unsigned int flags);</code></pre><p>Note: glibc provides no wrapper for delete_module(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>The <b>delete_module</b>() system call attempts to remove the unused loadable module entry identified by <i>name</i>. If the module has an <i>exit</i> function, then that function is executed before unloading the module. The <i>flags</i> argument is used to modify the behavior of the system call, as described below. This system call requires privilege.</p>
<p>Module removal is attempted according to the following rules:</p>
<dl> 
<dt>(1)</dt> 
<dd>If there are other loaded modules that depend on (i.e., refer to symbols defined in) this module, then the call fails.</dd> 
<dt>(2)</dt> 
<dd>Otherwise, if the reference count for the module (i.e., the number of processes currently using the module) is zero, then the module is immediately unloaded.</dd> 
<dt>(3)</dt> 
<dd>If a module has a nonzero reference count, then the behavior depends on the bits set in <i>flags</i>. In normal usage (see NOTES), the <b>O_NONBLOCK</b> flag is always specified, and the <b>O_TRUNC</b> flag may additionally be specified.</dd> 
 
<dd>The various combinations for <i>flags</i> have the following effect:</dd>
</dl> <dl> 
<dt><b>flags == O_NONBLOCK</b></dt> 
<dd>The call returns immediately, with an error.</dd> 
<dt><b>flags == (O_NONBLOCK | O_TRUNC)</b></dt> 
<dd>The module is unloaded immediately, regardless of whether it has a nonzero reference count.</dd> 
<dt><b>(flags &amp; O_NONBLOCK) == 0</b></dt> 
<dd>If <i>flags</i> does not specify <b>O_NONBLOCK</b>, the following steps occur:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The module is marked so that no new references are permitted.</dd> 
<dt>•</dt> 
<dd>If the module's reference count is nonzero, the caller is placed in an uninterruptible sleep state (<b>TASK_UNINTERRUPTIBLE</b>) until the reference count is zero, at which point the call unblocks.</dd> 
<dt>•</dt> 
<dd>The module is unloaded in the usual way.</dd>
</dl> <p>The <b>O_TRUNC</b> flag has one further effect on the rules described above. By default, if a module has an <i>init</i> function but no <i>exit</i> function, then an attempt to remove the module fails. However, if <b>O_TRUNC</b> was specified, this requirement is bypassed.</p>
<p>Using the <b>O_TRUNC</b> flag is dangerous! If the kernel was not built with <b>CONFIG_MODULE_FORCE_UNLOAD</b>, this flag is silently ignored. (Normally, <b>CONFIG_MODULE_FORCE_UNLOAD</b> is enabled.) Using this flag taints the kernel (TAINT_FORCED_RMMOD).</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBUSY</b></dt> 
<dd>The module is not &quot;live&quot; (i.e., it is still being initialized or is already marked for removal); or, the module has an <i>init</i> function but has no <i>exit</i> function, and <b>O_TRUNC</b> was not specified in <i>flags</i>.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>name</i> refers to a location outside the process's accessible address space.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>No module by that name exists.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller was not privileged (did not have the <b>CAP_SYS_MODULE</b> capability), or module unloading is disabled (see <i>/proc/sys/kernel/modules_disabled</i> in <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)).</dd> 
<dt><b>EWOULDBLOCK</b></dt> 
<dd>Other modules depend on this module; or, <b>O_NONBLOCK</b> was specified in <i>flags</i>, but the reference count of this module is nonzero and <b>O_TRUNC</b> was not specified in <i>flags</i>.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>The <b>delete_module</b>() system call is not supported by glibc. No declaration is provided in glibc headers, but, through a quirk of history, glibc versions before glibc 2.23 did export an ABI for this system call. Therefore, in order to employ this system call, it is (before glibc 2.23) sufficient to manually declare the interface in your code; alternatively, you can invoke the system call using <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2).</p> <h3>Linux 2.4 and earlier</h3>
<p>In Linux 2.4 and earlier, the system call took only one argument:</p>
<p><b> int delete_module(const char *</b><i>name</i><b>);</b></p>
<p>If <i>name</i> is NULL, all unused modules marked auto-clean are removed.</p>
<p>Some further details of differences in the behavior of <b>delete_module</b>() in Linux 2.4 and earlier are <i>not</i> currently explained in this manual page.</p> <h2>NOTES</h2>
<p>The uninterruptible sleep that may occur if <b>O_NONBLOCK</b> is omitted from <i>flags</i> is considered undesirable, because the sleeping process is left in an unkillable state. As at Linux 3.7, specifying <b>O_NONBLOCK</b> is optional, but in future kernels it is likely to become mandatory.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-create_module/">create_module</a></b>(2), <b><a href="/docs/linux/man/2-init_module/">init_module</a></b>(2), <b><a href="/docs/linux/man/2-query_module/">query_module</a></b>(2), <b><a href="/docs/linux/man/8-lsmod/">lsmod</a></b>(8), <b><a href="/docs/linux/man/8-modprobe/">modprobe</a></b>(8), <b><a href="/docs/linux/man/8-rmmod/">rmmod</a></b>(8)</p>
