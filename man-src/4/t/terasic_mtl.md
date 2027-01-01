---
title: "terasic_mtl(4)"
name: "terasic_mtl"
section: "4"
letter: "t"
url: "/docs/linux/man/4-terasic_mtl/"
description: "terasic_mtl – driver for the Terasic/Cambridge Multi-Touch LCD device"
---

<p><code>terasic_mtl</code> – driver for the Terasic/Cambridge Multi-Touch LCD device</p> <h2>SYNOPSIS</h2>
<p>device terasic_mtl</p><p>In /boot/device.hints: hint.terasic_mtl.0.at="nexus0" hint.terasic_mtl.0.reg_maddr=0x70400000 hint.terasic_mtl.0.reg_msize=0x1000 hint.terasic_mtl.0.pixel_maddr=0x70000000 hint.terasic_mtl.0.pixel_msize=0x177000 hint.terasic_mtl.0.text_maddr=0x70177000 hint.terasic_mtl.0.text_msize=0x2000</p><h2>DESCRIPTION</h2>
<p>The <code>terasic_mtl</code> device driver provides support for the Terasic Multi-Touch LCD combined as controlled by a University of Cambridge's IP Core. Three device nodes are instantiated, representing various services supported by the device:</p>
<dl> 
<dt>terasic_regX</dt> 
<dd>Memory-mapped register interface, including touch screen input.</dd> 
<dt>terasic_pixelX</dt> 
<dd>Memory-mapped pixel-oriented frame buffer.</dd> 
<dt>terasic_textX</dt> 
<dd>Memory-mapped text-oriented frame buffer.</dd>
</dl>
<p><code>terasic_mtl</code> devices are also attached to the syscons(4) framework, which implements a VT-compatible terminal connected to the <a href="/docs/linux/man/4-tty/">tty</a>(4) framework. <code>ttyvX</code> device nodes may be added to ttys(5) in order to launch <a href="/docs/linux/man/1-login/">login</a>(1) sessions at boot.</p>
<p>Register, text, and pixel devices may be accessed using <a href="/docs/linux/man/2-read/">read</a>(2) and <a href="/docs/linux/man/2-write/">write</a>(2) system calls, and also memory mapped using <a href="/docs/linux/man/2-mmap/">mmap</a>(2).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-login/">login</a>(1), <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), <a href="/docs/linux/man/2-mmap/">mmap</a>(2), <a href="/docs/linux/man/2-poll/">poll</a>(2), <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), syscons(4), <a href="/docs/linux/man/4-tty/">tty</a>(4), ttys(5)</p> <h2>HISTORY</h2>
<p>The <code>terasic_mtl</code> device driver first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>The <code>terasic_mtl</code> device driver and this manual page were developed by SRI International and the University of Cambridge Computer Laboratory under DARPA/AFRL contract (FA8750-10-C-0237) (“CTSRD”), as part of the DARPA CRASH research programme. This device driver was written by Robert N. M. Watson.</p> <h2>BUGS</h2>
<p>The syscons(4) attachment does not support the hardware cursor feature.</p>
<p>A more structured interface to control registers using the <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) system call, would sometimes be preferable to memory mapping. For touch screen input, it would be highly desirable to offer a streaming interface whose events can be managed using <a href="/docs/linux/man/2-poll/">poll</a>(2) and related system calls, with the kernel performing polling rather than the userspace application.</p>
<p><code>terasic_mtl</code> supports only a <code>nexus</code> bus attachment, which is appropriate for system-on-chip busses such as Altera's Avalon bus. If the IP core is configured off of another bus type, then additional bus attachments will be required.</p>
