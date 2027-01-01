---
title: "snp(4)"
name: "snp"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snp/"
description: "snp – tty snoop interface"
---

<p><code>snp</code> – tty snoop interface</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/snoop.h&gt;
int
ioctl(fd, SNPSTTY, &amp;dev);
int
ioctl(fd, SNPGTTY, &amp;dev);
int
ioctl(fd, FIONREAD, &amp;result);</code></pre><h2>DESCRIPTION</h2>
<p>/dev/snp is a snoop device which allows users to attach to any tty and watch activities on it. The kernel must be compiled with <code>device snp</code>, or the <code>snp</code> module must be loaded, for these devices to be available.</p>
<p>To associate a given <code>snp</code> device with a tty to be observed, open the <code>snp</code> device and a tty device, and then issue the <code>SNPSTTY</code> ioctl on <code>snp</code> device. The argument passed to the <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) is the address of a variable of type <var>int</var>, holding the file descriptor of a tty device. To detach the <code>snp</code> device from a tty use a pointer to a value of -1.</p>
<p>The <code>SNPGTTY</code> ioctl returns information about the current tty attached to the open <code>snp</code> device.</p>
<p>The <code>FIONREAD</code> ioctl returns a positive value equal to the number of characters in a read buffer. Special values defined are:</p>
<dl> 
<dt><code>SNP_OFLOW</code></dt> 
<dd>device overflow occurred, device detached.</dd> 
<dt><code>SNP_TTYCLOSE</code></dt> 
<dd>tty not attached.</dd> 
<dt><code>SNP_DETACH</code></dt> 
<dd><code>snp</code> device has been detached by user or tty device has been closed and detached.</dd>
</dl> <h2>SEE ALSO</h2>
<p>pty(4), sio(4), kldload(8), watch(8)</p> <h2>HISTORY</h2>
<p>The <code>snp</code> device first appeared in FreeBSD 2.1. In FreeBSD 8.0 the <code>snp</code> driver was rewritten to work with the replaced TTY subsystem.</p> <h2>AUTHORS</h2>
<p>The author of the current implementation is Ed Schouten &lt;<a href="mailto:ed@FreeBSD.org">ed@FreeBSD.org</a>&gt;. Previous versions of <code>snp</code> were based on code written by Ugen J.S. Antsilevich &lt;<a href="mailto:ugen@NetVision.net.il">ugen@NetVision.net.il</a>&gt;.</p> <h2>BUGS</h2>
<p>This version of <code>snp</code> does not return proper error codes when calling <code>FIONREAD</code>. It also does not allow <code>SNPSTTY</code> to detach itself from the TTY.</p>
