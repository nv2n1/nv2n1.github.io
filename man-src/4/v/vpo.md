---
title: "vpo(4)"
name: "vpo"
section: "4"
letter: "v"
url: "/docs/linux/man/4-vpo/"
description: "vpo – parallel to SCSI interface driver"
---

<p><code>vpo</code> – parallel to SCSI interface driver</p> <h2>SYNOPSIS</h2>
<p>device vpo</p><p>For one or more SCSI busses: device scbus</p><h2>DESCRIPTION</h2>
<p>The <code>vpo</code> driver provide access to parallel port Iomega Zip and Jaz drives.</p> <h2>DEPRECATION NOTICE</h2>
<p>The <code>vpo</code> driver is not present in FreeBSD 13.0 and later.</p> <h2>HARDWARE</h2>
<p>The <code>vpo</code> driver supports the following parallel to SCSI interfaces:</p>

<ul> <li>Adaptec AIC-7110 Parallel to SCSI interface (built-in to Iomega ZIP drives)</li> <li>Iomega Jaz Traveller interface</li> <li>Iomega MatchMaker SCSI interface (built-in to Iomega ZIP+ drives)</li>
</ul> <h2>USAGE</h2>
<p>The driver should let you use a printer connected to the drive while transferring data.</p>
<p>DOS and FreeBSD file systems are supported. When mounting a DOS file system or formatting a FreeBSD file system, check the slice of the disk with the gpart(8) utility.</p>
<p>In order to unixify a ZIP disk, put the following in /etc/disktab:</p> <pre>zip|zip 100:\
        :ty=removable:se#512:nc#96:nt#64:ns#32:\
        :pa#196608:oa#0:ba#4096:fa#512:\
        :pb#196608:ob#0:bb#4096:fb#512:\
        :pc#196608:oc#0:bc#4096:fc#512:</pre> <p>and use bsdlabel(8).</p>
<p>If you have trouble with your driver, your parallel chipset may not run properly at the detected mode (NIBBLE, PS2 or EPP). Tune the ppc(4) bootflags to force other modes.</p> <h2>SEE ALSO</h2>
<p>da(4), lpt(4), ppbus(4), ppc(4), scsi(4)</p> <h2>HISTORY</h2>
<p>The <code>vpo</code> manual page first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Nicolas Souchu.</p> <h2>BUGS</h2>
<p>During boot, the driver first tries to detect a classic ZIP, then a ZIP+. The ZIP+ detection is intrusive and may send erroneous characters to your printer if the drive is not connected to your parallel port.</p>
