---
title: "altera_avgen(4)"
name: "altera_avgen"
section: "4"
letter: "a"
url: "/docs/linux/man/4-altera_avgen/"
description: "altera_avgen – driver for generic Altera Avalon-bus-attached, memory-mapped devices"
---

<p><code>altera_avgen</code> – driver for generic Altera Avalon-bus-attached, memory-mapped devices</p> <h2>SYNOPSIS</h2>
<p>device altera_avgen</p><p>In /boot/device.hints: hint.altera_avgen.0.at="nexus0" hint.altera_avgen.0.maddr=0x7f00a000 hint.altera_avgen.0.msize=20 hint.altera_avgen.0.width=4 hint.altera_avgen.0.fileio="rw" hint.altera_avgen.0.devname="berirom"</p><h2>DESCRIPTION</h2>
<p>The <code>altera_avgen</code> device driver provides generic support for memory-mapped devices on the Altera Avalon bus. device.hints entries configure the address, size, I/O disposition, and /dev device node name that will be used. The <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), and <a href="/docs/linux/man/2-mmap/">mmap</a>(2) system calls (and variations) may be used on <code>altera_avgen</code> device nodes, subject to constraints imposed using device.hints entries. Although reading and writing mapped memory is supported, <code>altera_avgen</code> does not currently support directing device interrupts to userspace.</p>
<p>A number of device.hints sub-fields are available to configure <code>altera_avgen</code> device instances:</p>
<dl> 
<dt>maddr</dt> 
<dd>base physical address of the memory region to export; must be aligned to <code>width</code></dd> 
<dt>msize</dt> 
<dd>length of the memory region export; must be aligned to <code>width</code></dd> 
<dt>width</dt> 
<dd>Granularity at which <a href="/docs/linux/man/2-read/">read</a>(2) and <a href="/docs/linux/man/2-write/">write</a>(2) operations will be performed. Larger requests will be broken down into <code>width -sized</code> operations; smaller requests will be rejected. I/O operations must be aligned to <code>width</code>.</dd> 
<dt>fileio</dt> 
<dd>allowed file descriptor operations; <code>r</code> authorizes <a href="/docs/linux/man/2-read/">read</a>(2); <code>w</code> authorizes <a href="/docs/linux/man/2-write/">write</a>(2).</dd> 
<dt>mmapio</dt> 
<dd>allowed <a href="/docs/linux/man/2-mmap/">mmap</a>(2) permissions; <code>w</code> authorizes <code>PROT_WRITE</code>; <code>r</code> authorizes <code>PROT_READ</code>; <code>x</code> authorizes <code>PROT_EXEC</code>.</dd> 
<dt>devname</dt> 
<dd>specifies a device name relative to /dev.</dd> 
<dt>devunit</dt> 
<dd>specifies a device unit number; no unit number is used if this is unspecified.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-mmap/">mmap</a>(2), <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2)</p> <h2>HISTORY</h2>
<p>The <code>altera_avgen</code> device driver first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>The <code>altera_avgen</code> device driver and this manual page were developed by SRI International and the University of Cambridge Computer Laboratory under DARPA/AFRL contract (FA8750-10-C-0237) (“CTSRD”), as part of the DARPA CRASH research programme. This device driver was written by Robert N. M. Watson.</p> <h2>BUGS</h2>
<p><code>altera_avgen</code> is intended to support the writing of userspace device drivers; however, it does not permit directing interrupts to userspace, only memory-mapped I/O.</p>
<p><code>altera_avgen</code> supports only a <code>nexus</code> bus attachment, which is appropriate for system-on-chip busses such as Altera's Avalon bus. If the target device is off of another bus type, then additional bus attachments will be required.</p>
