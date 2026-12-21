---

title: "finit_module(2)"
name: "finit_module"
section: "2"
letter: "f"
url: "/docs/linux/man/2-finit_module/"
description: "init_module, finit_module – load a kernel module"
---

<p>init_module, finit_module – load a kernel module</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/module.h&gt;    /* Definition of MODULE_* constants */
#include &lt;sys/syscall.h&gt;     /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(unsigned long size;
            SYS_init_module,
            void module_image[size], unsigned long size,
            const char *param_values);
int syscall(SYS_finit_module, int fd,
            const char *param_values, int flags);</code></pre><p>Note: glibc provides no wrappers for these system calls, necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p><b>init_module</b>() loads an ELF image into kernel space, performs any necessary symbol relocations, initializes module parameters to values provided by the caller, and then runs the module's <i>init</i> function. This system call requires privilege.</p>
<p>The <i>module_image</i> argument points to a buffer containing the binary image to be loaded; <i>size</i> specifies the size of that buffer. The module image should be a valid ELF image, built for the running kernel.</p>
<p>The <i>param_values</i> argument is a string containing space-delimited specifications of the values for module parameters (defined inside the module using <b>module_param</b>() and <b>module_param_array</b>()). The kernel parses this string and initializes the specified parameters. Each of the parameter specifications has the form:</p>
<p> <i>name</i>[<b>=</b><i>value</i>[<b>,</b><i>value</i>...]]</p>
<p>The parameter <i>name</i> is one of those defined within the module using <i>module_param</i>() (see the Linux kernel source file <i>include/linux/moduleparam.h</i>). The parameter <i>value</i> is optional in the case of <i>bool</i> and <i>invbool</i> parameters. Values for array parameters are specified as a comma-separated list.</p> <h3>finit_module()</h3>
<p>The <b>finit_module</b>() system call is like <b>init_module</b>(), but reads the module to be loaded from the file descriptor <i>fd</i>. It is useful when the authenticity of a kernel module can be determined from its location in the filesystem; in cases where that is possible, the overhead of using cryptographically signed modules to determine the authenticity of a module can be avoided. The <i>param_values</i> argument is as for <b>init_module</b>().</p>
<p>The <i>flags</i> argument modifies the operation of <b>finit_module</b>(). It is a bit mask value created by ORing together zero or more of the following flags:</p>
<dl> 
<dt><b>MODULE_INIT_IGNORE_MODVERSIONS</b></dt> 
<dd>Ignore symbol version hashes.</dd> 
<dt><b>MODULE_INIT_IGNORE_VERMAGIC</b></dt> 
<dd>Ignore kernel version magic.</dd> 
<dt><b>MODULE_INIT_COMPRESSED_FILE</b> (since Linux 5.17)</dt> 
<dd>Use in-kernel module decompression.</dd>
</dl>
<p>There are some safety checks built into a module to ensure that it matches the kernel against which it is loaded. These checks are recorded when the module is built and verified when the module is loaded. First, the module records a &quot;vermagic&quot; string containing the kernel version number and prominent features (such as the CPU type). Second, if the module was built with the <b>CONFIG_MODVERSIONS</b> configuration option enabled, a version hash is recorded for each symbol the module uses. This hash is based on the types of the arguments and return value for the function named by the symbol. In this case, the kernel version number within the &quot;vermagic&quot; string is ignored, as the symbol version hashes are assumed to be sufficiently reliable.</p>
<p>Using the <b>MODULE_INIT_IGNORE_VERMAGIC</b> flag indicates that the &quot;vermagic&quot; string is to be ignored, and the <b>MODULE_INIT_IGNORE_MODVERSIONS</b> flag indicates that the symbol version hashes are to be ignored. If the kernel is built to permit forced loading (i.e., configured with <b>CONFIG_MODULE_FORCE_LOAD</b>), then loading continues, otherwise it fails with the error <b>ENOEXEC</b> as expected for malformed modules.</p>
<p>If the kernel was build with <b>CONFIG_MODULE_DECOMPRESS</b>, the in-kernel decompression feature can be used. User-space code can check if the kernel supports decompression by reading the <i>/sys/module/compression</i> attribute. If the kernel supports decompression, the compressed file can directly be passed to <b>finit_module</b>() using the <b>MODULE_INIT_COMPRESSED_FILE</b> flag. The in-kernel module decompressor supports the following compression algorithms:</p>
 <dl> 
<dt>•</dt> 
<dd><i>gzip</i> (since Linux 5.17)</dd> 
<dt>•</dt> 
<dd><i>xz</i> (since Linux 5.17)</dd> 
<dt>•</dt> 
<dd><i>zstd</i> (since Linux 6.2)</dd>
</dl> <p>The kernel only implements a single decompression method. This is selected during module generation accordingly to the compression method chosen in the kernel configuration.</p> <h2>RETURN VALUE</h2>
<p>On success, these system calls return 0. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADMSG</b> (since Linux 3.7)</dt> 
<dd>Module signature is misformatted.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>Timeout while trying to resolve a symbol reference by this module.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>An address argument referred to a location that is outside the process's accessible address space.</dd> 
<dt><b>ENOKEY</b> (since Linux 3.7)</dt> 
<dd>Module signature is invalid or the kernel does not have a key for this module. This error is returned only if the kernel was configured with <b>CONFIG_MODULE_SIG_FORCE</b>; if the kernel was not configured with this option, then an invalid or unsigned module simply taints the kernel.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller was not privileged (did not have the <b>CAP_SYS_MODULE</b> capability), or module loading is disabled (see <i>/proc/sys/kernel/modules_disabled</i> in <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)).</dd>
</dl>
<p>The following errors may additionally occur for <b>init_module</b>():</p>
<dl> 
<dt><b>EEXIST</b></dt> 
<dd>A module with this name is already loaded.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>param_values</i> is invalid, or some part of the ELF image in <i>module_image</i> contains inconsistencies.</dd> 
<dt><b>ENOEXEC</b></dt> 
<dd>The binary image supplied in <i>module_image</i> is not an ELF image, or is an ELF image that is invalid or for a different architecture.</dd>
</dl>
<p>The following errors may additionally occur for <b>finit_module</b>():</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The file referred to by <i>fd</i> is not opened for reading.</dd> 
<dt><b>EFBIG</b></dt> 
<dd>The file referred to by <i>fd</i> is too large.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>flags</i> is invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The decompressor sanity checks failed, while loading a compressed module with flag <b>MODULE_INIT_COMPRESSED_FILE</b> set.</dd> 
<dt><b>ENOEXEC</b></dt> 
<dd><i>fd</i> does not refer to an open file.</dd> 
<dt><b>EOPNOTSUPP</b> (since Linux 5.17)</dt> 
<dd>The flag <b>MODULE_INIT_COMPRESSED_FILE</b> is set to load a compressed module, and the kernel was built without <b>CONFIG_MODULE_DECOMPRESS</b>.</dd> 
<dt><b>ETXTBSY</b> (since Linux 4.7)</dt> 
<dd>The file referred to by <i>fd</i> is opened for read-write.</dd>
</dl>
<p>In addition to the above errors, if the module's <i>init</i> function is executed and returns an error, then <b>init_module</b>() or <b>finit_module</b>() fails and <i>errno</i> is set to the value returned by the <i>init</i> function.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>finit_module</b>()</dt> 
<dd>Linux 3.8.</dd>
</dl>
<p>The <b>init_module</b>() system call is not supported by glibc. No declaration is provided in glibc headers, but, through a quirk of history, glibc versions before glibc 2.23 did export an ABI for this system call. Therefore, in order to employ this system call, it is (before glibc 2.23) sufficient to manually declare the interface in your code; alternatively, you can invoke the system call using <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2).</p> <h3>Linux 2.4 and earlier</h3>
<p>In Linux 2.4 and earlier, the <b>init_module</b>() system call was rather different:</p>
<p><b> #include &lt;linux/module.h&gt;</b></p>
<p><b> int init_module(const char *</b><i>name</i><b>, struct module *</b><i>image</i><b>);</b></p>
<p>(User-space applications can detect which version of <b>init_module</b>() is available by calling <b>query_module</b>(); the latter call fails with the error <b>ENOSYS</b> on Linux 2.6 and later.)</p>
<p>The older version of the system call loads the relocated module image pointed to by <i>image</i> into kernel space and runs the module's <i>init</i> function. The caller is responsible for providing the relocated image (since Linux 2.6, the <b>init_module</b>() system call does the relocation).</p>
<p>The module image begins with a module structure and is followed by code and data as appropriate. Since Linux 2.2, the module structure is defined as follows:</p>

<pre>struct module {
    unsigned long         size_of_struct;
    struct module        *next;
    const char           *name;
    unsigned long         size;
    long                  usecount;
    unsigned long         flags;
    unsigned int          nsyms;
    unsigned int          ndeps;
    struct module_symbol *syms;
    struct module_ref    *deps;
    struct module_ref    *refs;
    typeof(int (void))   *init;
    typeof(void (void))  *cleanup;
    const struct exception_table_entry *ex_table_start;
    const struct exception_table_entry *ex_table_end;
#ifdef __alpha__
    unsigned long gp;
#endif
};
</pre><p>All of the pointer fields, with the exception of <i>next</i> and <i>refs</i>, are expected to point within the module body and be initialized as appropriate for kernel space, that is, relocated with the rest of the module.</p> <h2>NOTES</h2>
<p>Information about currently loaded modules can be found in <i>/proc/modules</i> and in the file trees under the per-module subdirectories under <i>/sys/module</i>.</p>
<p>See the Linux kernel source file <i>include/linux/module.h</i> for some useful background information.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-create_module/">create_module</a></b>(2), <b><a href="/docs/linux/man/2-delete_module/">delete_module</a></b>(2), <b><a href="/docs/linux/man/2-query_module/">query_module</a></b>(2), <b><a href="/docs/linux/man/8-lsmod/">lsmod</a></b>(8), <b><a href="/docs/linux/man/8-modprobe/">modprobe</a></b>(8)</p>
