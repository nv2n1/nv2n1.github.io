---

title: "s390_pci_mmio_write(2)"
name: "s390_pci_mmio_write"
section: "2"
letter: "s"
url: "/docs/linux/man/2-s390_pci_mmio_write/"
description: "s390_pci_mmio_write, s390_pci_mmio_read – transfer data to/from PCI MMIO memory page"
---

<p>s390_pci_mmio_write, s390_pci_mmio_read – transfer data to/from PCI MMIO memory page</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(size_t length;
            SYS_s390_pci_mmio_write, unsigned long mmio_addr,
            const void user_buffer[length], size_t length);
int syscall(size_t length;
            SYS_s390_pci_mmio_read, unsigned long mmio_addr,
            void user_buffer[length], size_t length);</code></pre><p>Note: glibc provides no wrappers for these system calls, necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>The <b>s390_pci_mmio_write</b>() system call writes <i>length</i> bytes of data from the user-space buffer <i>user_buffer</i> to the PCI MMIO memory location specified by <i>mmio_addr</i>. The <b>s390_pci_mmio_read</b>() system call reads <i>length</i> bytes of data from the PCI MMIO memory location specified by <i>mmio_addr</i> to the user-space buffer <i>user_buffer</i>.</p>
<p>These system calls must be used instead of the simple assignment or data-transfer operations that are used to access the PCI MMIO memory areas mapped to user space on the Linux System z platform. The address specified by <i>mmio_addr</i> must belong to a PCI MMIO memory page mapping in the caller's address space, and the data being written or read must not cross a page boundary. The <i>length</i> value cannot be greater than the system page size.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>s390_pci_mmio_write</b>() and <b>s390_pci_mmio_read</b>() return 0. On failure, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>The address in <i>mmio_addr</i> is invalid.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>user_buffer</i> does not point to a valid location in the caller's address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid <i>length</i> argument.</dd> 
<dt><b>ENODEV</b></dt> 
<dd>PCI support is not enabled.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux on s390.</p> <h2>HISTORY</h2>
<p>Linux 3.19. System z EC12.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2)</p>
