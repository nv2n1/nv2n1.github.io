---
title: "pt(4)"
name: "pt"
section: "4"
letter: "p"
url: "/docs/linux/man/4-pt/"
description: "pt – SCSI processor type driver"
---

<p><code>pt</code> – SCSI processor type driver</p> <h2>SYNOPSIS</h2>
<pre><code>device pt</code></pre><h2>DESCRIPTION</h2>
<p>The <code>pt</code> driver provides support for a SCSI processor type device. These are usually scanners and other devices using the SCSI link as a communication interface with device specific commands embedded in the data stream.</p>
<p>A SCSI adapter must be separately configured into the system before this driver can be used.</p>
<p>This device supports <a href="/docs/linux/man/2-read/">read</a>(2) and <a href="/docs/linux/man/2-write/">write</a>(2), and the <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls described below.</p> <h2>IOCTLS</h2>
<p>The following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls are supported by the <code>pt</code> driver. They are defined in the header file <code>&lt;sys/ptio.h&gt;</code>.</p>
<dl> 
<dt>PTIOCGETTIMEOUT</dt> 
<dd>This ioctl allows userland applications to fetch the current <code>pt</code> driver read and write timeout. The value returned is in seconds.</dd> 
<dt>PTIOCSETTIMEOUT</dt> 
<dd>This ioctl allows userland applications to set the current <code>pt</code> driver read and write timeouts. The value should be in seconds.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/pt<var>N</var></dt> 
<dd>the <var>N</var>th processor device.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cam(4)</p> <h2>HISTORY</h2>
<p>The <code>pt</code> driver appeared in FreeBSD 2.1.</p>
