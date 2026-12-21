---

title: "kexec_file_load(2)"
name: "kexec_file_load"
section: "2"
letter: "k"
url: "/docs/linux/man/2-kexec_file_load/"
description: "kexec_load, kexec_file_load – load a new kernel for later execution"
---

<p>kexec_load, kexec_file_load – load a new kernel for later execution</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/kexec.h&gt;      /* Definition of KEXEC_* constants */
#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_kexec_load, unsigned long entry,
             unsigned long nr_segments,
             struct kexec_segment segments[nr_segments],
             unsigned long flags);
long syscall(SYS_kexec_file_load, int kernel_fd, int initrd_fd,
             unsigned long cmdline_len, const char cmdline[cmdline_len],
             unsigned long flags);</code></pre><p>Note: glibc provides no wrappers for these system calls, necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>The <b>kexec_load</b>() system call loads a new kernel that can be executed later by <b><a href="/docs/linux/man/2-reboot/">reboot</a></b>(2).</p>
<p>The <i>flags</i> argument is a bit mask that controls the operation of the call. The following values can be specified in <i>flags</i>:</p>
<dl> 
<dt><b>KEXEC_ON_CRASH</b> (since Linux 2.6.13)</dt> 
<dd>Execute the new kernel automatically on a system crash. This &quot;crash kernel&quot; is loaded into an area of reserved memory that is determined at boot time using the <i>crashkernel</i> kernel command-line parameter. The location of this reserved memory is exported to user space via the <i>/proc/iomem</i> file, in an entry labeled &quot;Crash kernel&quot;. A user-space application can parse this file and prepare a list of segments (see below) that specify this reserved memory as destination. If this flag is specified, the kernel checks that the target segments specified in <i>segments</i> fall within the reserved region.</dd> 
<dt><b>KEXEC_PRESERVE_CONTEXT</b> (since Linux 2.6.27)</dt> 
<dd>Preserve the system hardware and software states before executing the new kernel. This could be used for system suspend. This flag is available only if the kernel was configured with <b>CONFIG_KEXEC_JUMP</b>, and is effective only if <i>nr_segments</i> is greater than 0.</dd>
</dl>
<p>The high-order bits (corresponding to the mask 0xffff0000) of <i>flags</i> contain the architecture of the to-be-executed kernel. Specify (OR) the constant <b>KEXEC_ARCH_DEFAULT</b> to use the current architecture, or one of the following architecture constants <b>KEXEC_ARCH_386</b>, <b>KEXEC_ARCH_68K</b>, <b>KEXEC_ARCH_X86_64</b>, <b>KEXEC_ARCH_PPC</b>, <b>KEXEC_ARCH_PPC64</b>, <b>KEXEC_ARCH_IA_64</b>, <b>KEXEC_ARCH_ARM</b>, <b>KEXEC_ARCH_S390</b>, <b>KEXEC_ARCH_SH</b>, <b>KEXEC_ARCH_MIPS</b>, and <b>KEXEC_ARCH_MIPS_LE</b>. The architecture must be executable on the CPU of the system.</p>
<p>The <i>entry</i> argument is the physical entry address in the kernel image. The <i>nr_segments</i> argument is the number of segments pointed to by the <i>segments</i> pointer; the kernel imposes an (arbitrary) limit of 16 on the number of segments. The <i>segments</i> argument is an array of <i>kexec_segment</i> structures which define the kernel layout:</p>

<pre>struct kexec_segment {
    void   *buf;        /* Buffer in user space */
    size_t  bufsz;      /* Buffer length in user space */
    void   *mem;        /* Physical address of kernel */
    size_t  memsz;      /* Physical address length */
};
</pre><p>The kernel image defined by <i>segments</i> is copied from the calling process into the kernel either in regular memory or in reserved memory (if <b>KEXEC_ON_CRASH</b> is set). The kernel first performs various sanity checks on the information passed in <i>segments</i>. If these checks pass, the kernel copies the segment data to kernel memory. Each segment specified in <i>segments</i> is copied as follows:</p>
<dl> 
<dt>•</dt> 
<dd><i>buf</i> and <i>bufsz</i> identify a memory region in the caller's virtual address space that is the source of the copy. The value in <i>bufsz</i> may not exceed the value in the <i>memsz</i> field.</dd> 
<dt>•</dt> 
<dd><i>mem</i> and <i>memsz</i> specify a physical address range that is the target of the copy. The values specified in both fields must be multiples of the system page size.</dd> 
<dt>•</dt> 
<dd><i>bufsz</i> bytes are copied from the source buffer to the target kernel buffer. If <i>bufsz</i> is less than <i>memsz</i>, then the excess bytes in the kernel buffer are zeroed out.</dd>
</dl>
<p>In case of a normal kexec (i.e., the <b>KEXEC_ON_CRASH</b> flag is not set), the segment data is loaded in any available memory and is moved to the final destination at kexec reboot time (e.g., when the <b><a href="/docs/linux/man/8-kexec/">kexec</a></b>(8) command is executed with the <i>-e</i> option).</p>
<p>In case of kexec on panic (i.e., the <b>KEXEC_ON_CRASH</b> flag is set), the segment data is loaded to reserved memory at the time of the call, and, after a crash, the kexec mechanism simply passes control to that kernel.</p>
<p>The <b>kexec_load</b>() system call is available only if the kernel was configured with <b>CONFIG_KEXEC</b>.</p> <h3>kexec_file_load()</h3>
<p>The <b>kexec_file_load</b>() system call is similar to <b>kexec_load</b>(), but it takes a different set of arguments. It reads the kernel to be loaded from the file referred to by the file descriptor <i>kernel_fd</i>, and the initrd (initial RAM disk) to be loaded from file referred to by the file descriptor <i>initrd_fd</i>. The <i>cmdline</i> argument is a pointer to a buffer containing the command line for the new kernel. The <i>cmdline_len</i> argument specifies size of the buffer. The last byte in the buffer must be a null byte ('\0').</p>
<p>The <i>flags</i> argument is a bit mask which modifies the behavior of the call. The following values can be specified in <i>flags</i>:</p>
<dl> 
<dt><b>KEXEC_FILE_UNLOAD</b></dt> 
<dd>Unload the currently loaded kernel.</dd> 
<dt><b>KEXEC_FILE_ON_CRASH</b></dt> 
<dd>Load the new kernel in the memory region reserved for the crash kernel (as for <b>KEXEC_ON_CRASH</b>). This kernel is booted if the currently running kernel crashes.</dd> 
<dt><b>KEXEC_FILE_NO_INITRAMFS</b></dt> 
<dd>Loading initrd/initramfs is optional. Specify this flag if no initramfs is being loaded. If this flag is set, the value passed in <i>initrd_fd</i> is ignored.</dd>
</dl>
<p>The <b>kexec_file_load</b>() system call was added to provide support for systems where &quot;kexec&quot; loading should be restricted to only kernels that are signed. This system call is available only if the kernel was configured with <b>CONFIG_KEXEC_FILE</b>.</p> <h2>RETURN VALUE</h2>
<p>On success, these system calls returns 0. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EADDRNOTAVAIL</b></dt> 
<dd>The <b>KEXEC_ON_CRASH</b> flags was specified, but the region specified by the <i>mem</i> and <i>memsz</i> fields of one of the <i>segments</i> entries lies outside the range of memory reserved for the crash kernel.</dd> 
<dt><b>EADDRNOTAVAIL</b></dt> 
<dd>The value in a <i>mem</i> or <i>memsz</i> field in one of the <i>segments</i> entries is not a multiple of the system page size.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>kernel_fd</i> or <i>initrd_fd</i> is not a valid file descriptor.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>Another crash kernel is already being loaded or a crash kernel is already in use.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>flags</i> is invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value of a <i>bufsz</i> field in one of the <i>segments</i> entries exceeds the value in the corresponding <i>memsz</i> field.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>nr_segments</i> exceeds <b>KEXEC_SEGMENT_MAX</b> (16).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Two or more of the kernel target buffers overlap.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value in <i>cmdline[cmdline_len-1]</i> is not '\0'.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The file referred to by <i>kernel_fd</i> or <i>initrd_fd</i> is empty (length zero).</dd> 
<dt><b>ENOEXEC</b></dt> 
<dd><i>kernel_fd</i> does not refer to an open file, or the kernel can't load this file. Currently, the file must be a bzImage and contain an x86 kernel that is loadable above 4 GiB in memory (see the kernel source file <i>Documentation/arch/x86/boot.rst</i>).</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Could not allocate memory.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not have the <b>CAP_SYS_BOOT</b> capability.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>kexec_load</b>()</dt> 
<dd>Linux 2.6.13.</dd> 
<dt><b>kexec_file_load</b>()</dt> 
<dd>Linux 3.17.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-reboot/">reboot</a></b>(2), <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2), <b><a href="/docs/linux/man/8-kexec/">kexec</a></b>(8)</p>
<p>The kernel source files <i>Documentation/kdump/kdump.rst</i> and <i>Documentation/admin-guide/kernel-parameters.txt</i></p>
