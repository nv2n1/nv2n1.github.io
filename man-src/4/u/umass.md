---
title: "umass(4)"
name: "umass"
section: "4"
letter: "u"
url: "/docs/linux/man/4-umass/"
description: "umass – USB Mass Storage Devices driver"
---

<p><code>umass</code> – USB Mass Storage Devices driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device scbus device usb device umass</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>umass_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>umass</code> driver provides support for Mass Storage devices that attach to the USB port.</p>
<p>To use the <code>umass</code> driver, usb(4) and one of uhci(4) or ohci(4) or ehci(4) or xhci(4) must be configured in the kernel. Additionally, since <code>umass</code> uses the SCSI subsystem and sometimes acts as a SCSI device, it requires da(4) and scbus(4) to be included in the kernel.</p> <h2>EXAMPLES</h2> <pre>device umass
device scbus
device da
device pass</pre> <p>Add the <code>umass</code> driver to the kernel.</p> <pre>camcontrol rescan 0:0:0
camcontrol rescan 0:0:1
camcontrol rescan 0:0:2
camcontrol rescan 0:0:3</pre> <p>Rescan all slots on a multi-slot flash reader, where the slots map to separate LUNs on a single SCSI ID. Typically only the first slot will be enabled at boot time. This assumes that the flash reader is the first SCSI bus in the system and has 4 slots.</p> <h2>SEE ALSO</h2>
<p>cfumass(4), ehci(4), ohci(4), uhci(4), usb(4), xhci(4), camcontrol(8)</p> <h2>AUTHORS</h2>
<p>The <code>umass</code> driver was written by MAEKAWA Masahide &lt;<a href="mailto:bishop@rr.iij4u.or.jp">bishop@rr.iij4u.or.jp</a>&gt; and Nick Hibma &lt;<a href="mailto:n_hibma@FreeBSD.org">n_hibma@FreeBSD.org</a>&gt;.</p>
<p>This manual page was written by Nick Hibma &lt;<a href="mailto:n_hibma@FreeBSD.org">n_hibma@FreeBSD.org</a>&gt;.</p>
