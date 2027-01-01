---
title: "ksyms(4)"
name: "ksyms"
section: "4"
letter: "k"
url: "/docs/linux/man/4-ksyms/"
description: "ksyms – kernel symbol table interface"
---

<p><code>ksyms</code> – kernel symbol table interface</p> <h2>SYNOPSIS</h2>
<pre><code>device ksyms</code></pre><h2>DESCRIPTION</h2>
<p>The /dev/ksyms character device provides a read-only interface to a snapshot of the kernel symbol table. The in-kernel symbol manager is designed to be able to handle many types of symbols tables, however, only <a href="/docs/linux/man/5-elf/">elf</a>(5) symbol tables are supported by this device. The ELF format image contains two sections: a symbol table and a corresponding string table.</p> <dl> 
<dt><code>Symbol Table</code></dt> 
<dd>The SYMTAB section contains the symbol table entries present in the current running kernel, including the symbol table entries of any loaded modules. The symbols are ordered by the kernel module load time starting with kernel file symbols first, followed by the first loaded module's symbols and so on.</dd> 
<dt><code>String Table</code></dt> 
<dd>The STRTAB section contains the symbol name strings from the kernel and any loaded modules that the symbol table entries reference.</dd>
</dl> <p>Elf formatted symbol table data read from the /dev/ksyms file represents the state of the kernel at the time when the device is opened. Since /dev/ksyms has no text or data, most of the fields are initialized to NULL. The <code>ksyms</code> driver does not block the loading or unloading of modules into the kernel while the /dev/ksyms file is open but may contain stale data.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/ksyms</dt> <dd style="width: auto;"> </dd>
</dl> <h2>ERRORS</h2>
<p>An <a href="/docs/linux/man/2-open/">open</a>(2) of /dev/ksyms will fail if:</p>
<dl> 
<dt>[<code>EBUSY</code>]</dt> 
<dd>The device is already open. A process must close /dev/ksyms before it can be opened again.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>There is a resource shortage in the kernel.</dd> 
<dt>[<code>ENXIO</code>]</dt> 
<dd>The driver was unsuccessful in creating a snapshot of the kernel symbol table. This may occur if the kernel was in the process of loading or unloading a module.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nlist/">nlist</a>(3), <a href="/docs/linux/man/5-elf/">elf</a>(5), kldload(8)</p> <h2>HISTORY</h2>
<p>A <code>ksyms</code> device exists in many different operating systems. This implementation is similar in function to the Solaris and NetBSD <code>ksyms</code> driver.</p>
<p>The <code>ksyms</code> driver first appeared in FreeBSD 8.0 to support lockstat(1).</p> <h2>AUTHORS</h2>
<p>The <code>ksyms</code> driver was written by Stacey Son &lt;<a href="mailto:sson@FreeBSD.org">sson@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>Because files can be dynamically linked into the kernel at any time the symbol information can vary. When you open the /dev/ksyms file, you have access to an ELF image which represents a snapshot of the state of the kernel symbol information at that instant in time. Keeping the device open does not block the loading or unloading of kernel modules. To get a new snapshot you must close and re-open the device.</p>
<p>A process is only allowed to open the /dev/ksyms file once at a time. The process must close the /dev/ksyms before it is allowed to open it again.</p>
