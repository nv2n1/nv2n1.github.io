---
title: "ncv(4)"
name: "ncv"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ncv/"
description: "ncv – NCR 53C500 based SCSI host adapter driver"
---

<p><code>ncv</code> – NCR 53C500 based SCSI host adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device scbus device ncv</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ncv_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ncv</code> driver provides access to the SCSI bus connected to an NCR 53C500 based PC-Card SCSI host adapter or an Adaptec AHA-2920 on the PCI bus.</p> <h2>HARDWARE</h2>
<p>The following devices are currently supported by the <code>ncv</code> driver:</p>

<ul> <li>I-O DATA PCSC-DV</li> <li>KME KXLC002 (TAXAN ICD-400PN, etc.), KXLC004, and UJDCD450</li> <li>Macnica Miracle SCSI-II mPS110</li> <li>Media Intelligent MSC-110, MSC-200</li> <li>New Media Corporation BASICS SCSI</li> <li>Qlogic Fast SCSI</li> <li>RATOC REX-9530, REX-5572 (SCSI only)</li>
</ul> <h2>DIAGNOSTICS</h2>
<p>The following error messages are sometimes returned:</p>
<dl> 
<dt>SCSI BUS RESET failed</dt> 
<dd>Usually returned when a failure occurs during the bus reset.</dd> 
<dt>CMD_NOP failed</dt> 
<dd>No operation or the operation has failed.</dd> 
<dt>CMD_NOP|CMD_DMA</dt> 
<dd>A failure occurred during the DMA read/write operations.</dd>
</dl>
<p>The <code>ncv</code> driver should return [<code>ENODEV</code>] when any of the previously noted failures occur.</p> <h2>SEE ALSO</h2>
<p>cardbus(4), cd(4), da(4), pccard(4), sa(4), scsi(4)</p> <h2>HISTORY</h2>
<p>The <code>ncv</code> device driver has been developed for NetBSD/pc98 and ported to FreeBSD. The <code>ncv</code> driver first appeared in FreeBSD 2.2 with PAO and merged in FreeBSD 4.2.</p> <h2>AUTHORS</h2>
<p>The <code>ncv</code> driver was written by Naofumi Honda. This manual page was written by Tom Rhodes &lt;<a href="mailto:trhodes@FreeBSD.org">trhodes@FreeBSD.org</a>&gt; and Noriaki Mitsunaga &lt;<a href="mailto:non@FreeBSD.org">non@FreeBSD.org</a>&gt;.</p>
