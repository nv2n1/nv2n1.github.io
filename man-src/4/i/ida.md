---
title: "ida(4)"
name: "ida"
section: "4"
letter: "i"
url: "/docs/linux/man/4-ida/"
description: "ida – Compaq Intelligent Drive Array Controllers"
---

<p><code>ida</code> – Compaq Intelligent Drive Array Controllers</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device scbus device ida</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ida_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The Compaq Intelligent Drive Array (IDA) technology is used to distribute data across an array of hard drives. It unites these hard drives into one or more high-performance logical drives. The drive array is managed by an array controller.</p>
<p>These controllers have the ability to provide fault tolerance for the connected drives and optionally provide write cache for the logical drives. It is also possible for an application to access the SCSI bus subsystem directly by using the pass-through interface.</p> <h2>HARDWARE</h2>
<p>The following controllers are supported by the <code>ida</code> driver:</p>

<ul> <li>Compaq SMART Array 221</li> <li>Compaq Integrated SMART Array Controller</li> <li>Compaq SMART Array 4200</li> <li>Compaq SMART Array 4250ES</li> <li>Compaq SMART 3200 Controller</li> <li>Compaq SMART 3100ES Controller</li> <li>Compaq SMART-2/DH Controller</li> <li>Compaq SMART-2/SL Controller</li> <li>Compaq SMART-2/P Controller</li>
</ul> <h2>IMPLEMENTATION NOTES</h2>
<p>Extreme caution should be exercised when using the pass-through interface. It is possible to interfere with normal system I/O and cause hangs if pass-through is used to an active device. Pass-through should only be used to a device that is otherwise quiescent.</p> <h2>SEE ALSO</h2>
<p>cam(4), pass(4), xpt(4), camcontrol(8)</p> <h2>AUTHORS</h2>
<p>The <code>ida</code> driver was written by Jonathan Lemon &lt;<a href="mailto:jlemon@FreeBSD.org">jlemon@FreeBSD.org</a>&gt; and Matthew N. Dodd &lt;<a href="mailto:mdodd@FreeBSD.org">mdodd@FreeBSD.org</a>&gt;. This manual page was written by Tom Rhodes &lt;<a href="mailto:trhodes@FreeBSD.org">trhodes@FreeBSD.org</a>&gt;.</p>
