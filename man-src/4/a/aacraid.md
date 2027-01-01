---
title: "aacraid(4)"
name: "aacraid"
section: "4"
letter: "a"
url: "/docs/linux/man/4-aacraid/"
description: "aacraid – Adaptec AACRAID Controller driver"
---

<p><code>aacraid</code> – Adaptec AACRAID Controller driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device pci device aacraid</p><p>To compile in debugging code: options AACRAID_DEBUG=N</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>aacraid_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>aacraid</code> driver provides support for the Adaptec by PMC RAID controllers, including Series 6/7/8 and upcoming families.</p>
<p>The RAID containers are handled via the <code>aacraidp0</code> bus. The physical buses are represented by the <code>aacraidp?</code> devices (beginning with aacraidp1). These devices enable the SCSI pass-passthrough interface and allows devices connected to the card such as CD-ROMs to be available via the CAM scsi(4) subsystem. Note that not all cards allow this interface to be enabled.</p>
<p>The /dev/aacraid? device nodes provide access to the management interface of the controller. One node exists per installed card. If the kernel is compiled with the <code>COMPAT_LINUX</code> option, or the aacraid_linux.ko and linux.ko modules are loaded, the Linux-compatible <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) interface for the management device will be enabled and will allow Linux-based management applications to control the card.</p> <h2>HARDWARE</h2>
<p>Controllers supported by the <code>aacraid</code> driver include:</p>

<ul> <li>Adaptec ASR-6405(T|E)</li> <li>Adaptec ASR-6445</li> <li>Adaptec ASR-6805(T|E|Q|TQ)</li> <li>Adaptec ASR-7085</li> <li>Adaptec ASR-7805(Q)</li> <li>Adaptec ASR-70165</li> <li>Adaptec ASR-71605(E|Q)</li> <li>Adaptec ASR-71685</li> <li>Adaptec ASR-72405</li> <li>Adaptec Series 8 cards</li>
</ul> <h2>FILES</h2>
<dl> 
<dt>/dev/aacraid?</dt> 
<dd>aacraid management interface</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Compiling with <code>AACRAID_DEBUG</code> set to a number between 0 and 3 will enable increasingly verbose debug messages.</p>
<p>The adapter can send status and alert messages asynchronously to the driver. These messages are printed on the system console, and are also queued for retrieval by a management application.</p> <h2>SEE ALSO</h2>
<p>kld(4), linux(4), scsi(4), kldload(8)</p> <h2>AUTHORS</h2>
<p>Achim Leubner &lt;<a href="mailto:achim@FreeBSD.org">achim@FreeBSD.org</a>&gt; <br/> Ed Maste &lt;<a href="mailto:emaste@FreeBSD.org">emaste@FreeBSD.org</a>&gt; <br/> Scott Long &lt;<a href="mailto:scottl@FreeBSD.org">scottl@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>The controller is not actually paused on suspend/resume.</p>
