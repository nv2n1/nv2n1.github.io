---
title: "targ(4)"
name: "targ"
section: "4"
letter: "t"
url: "/docs/linux/man/4-targ/"
description: "targ – SCSI target emulator driver"
---

<p><code>targ</code> – SCSI target emulator driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device targ</p><h2>DESCRIPTION</h2>
<p>The <code>targ</code> driver provides an interface for usermode programs to emulate SCSI target devices. A sample program that emulates a disk drive (similar to da(4)) can be found in /usr/share/examples/scsi_target.</p>
<p>The <code>targ</code> driver supplies the control device /dev/targ. After opening the device, the file descriptor must be bound to a specific bus/target/LUN and enabled to process CCBs using the <code>TARGIOCENABLE</code> ioctl. The process then uses <a href="/docs/linux/man/2-write/">write</a>(2) to send CCBs to the SIM and <a href="/docs/linux/man/2-poll/">poll</a>(2) or <a href="/docs/linux/man/2-kqueue/">kqueue</a>(2) to see if responses are ready. Pointers to completed CCBs are returned via <a href="/docs/linux/man/2-read/">read</a>(2). Any data transfers requested by the user CCBs are done via zero-copy IO.</p> <h2>IOCTLS</h2>
<p>The following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls are defined in the header file <code>&lt;cam/scsi/scsi_targetio.h&gt;</code>.</p>
<dl> 
<dt><code>TARGIOCENABLE</code></dt> 
<dd>(<var>struct ioc_enable_lun</var>) Enable target mode on the LUN specified by the following structure: <pre>struct ioc_enable_lun {
	path_id_t	path_id;
	target_id_t	target_id;
	lun_id_t	lun_id;
	int		grp6_len;
	int		grp7_len;
};</pre> <p>The selected path (bus), target, and LUN must not already be in use or <code>EADDRINUSE</code> is returned. If <var>grp6_len</var> or <var>grp7_len</var> are non-zero, reception of vendor-specific commands is enabled.</p> </dd> 
<dt><code>TARGIOCDISABLE</code></dt> 
<dd>Disable target mode and abort all pending CCBs. The CCBs may optionally be read as they complete. <code>TARGIOCENABLE</code> can then be called to activate a different LUN. Multiple disable calls have no effect. The <a href="/docs/linux/man/2-close/">close</a>(2) system call automatically disables target mode if enabled.</dd> 
<dt><code>TARGIOCDEBUG</code></dt> 
<dd>(<var>int</var>) Enables <code>CAM_PERIPH</code> debugging if the argument is non-zero, otherwise disables it.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><code>&lt;cam/scsi/scsi_targetio.h&gt;</code></dt> 
<dd>describes the usermode interface.</dd> 
<dt>/sys/cam/scsi/scsi_target.c</dt> 
<dd>is the driver source file.</dd> 
<dt>/dev/targ</dt> 
<dd>is the control device.</dd>
</dl> <h2>SEE ALSO</h2>
<p>/usr/share/examples/scsi_target, ahc(4), isp(4), scsi(4)</p>
<p><cite>FreeBSD Target Information, <a href="http://www.root.org/~nate/freebsd/">http://www.root.org/~nate/freebsd/</a>.</cite></p> <h2>AUTHORS</h2>
<p>The <code>targ</code> driver first appeared in FreeBSD 3.0 and was written by Justin T. Gibbs. It was rewritten for FreeBSD 5.0 by Nate Lawson &lt;<a href="mailto:nate@root.org">nate@root.org</a>&gt;.</p> <h2>BUGS</h2>
<p>Currently, only the ahc(4) and isp(4) drivers fully support target mode.</p>
<p>The ahc(4) driver does not support tagged queuing in target mode.</p>
