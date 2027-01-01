---
title: "mfi_linux(4)"
name: "mfi_linux"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mfi_linux/"
description: "mfi – LSI MegaRAID SAS driver"
---

<p><code>mfi</code> – LSI MegaRAID SAS driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device pci device mfi</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>mfi_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>This driver is for LSI's next generation PCI Express SAS RAID controllers. Access to RAID arrays (logical disks) from this driver is provided via /dev/mfid? device nodes. A simple management interface is also provided on a per-controller basis via the /dev/mfi? device node.</p>
<p>The <code>mfi</code> name is derived from the phrase &quot;MegaRAID Firmware Interface&quot;, which is substantially different than the old &quot;MegaRAID&quot; interface and thus requires a new driver. Older SCSI and SATA MegaRAID cards are supported by amr(4) and will not work with this driver.</p>
<p>Two sysctls are provided to tune the <code>mfi</code> driver's behavior when a request is made to remove a mounted volume. By default the driver will disallow any requests to remove a mounted volume. If the sysctl <var>dev.mfi.%d.delete_busy_volumes</var> is set to 1, then the driver will allow mounted volumes to be removed.</p>
<p>A tunable is provided to adjust the <code>mfi</code> driver's behaviour when attaching to a card. By default the driver will attach to all known cards with high probe priority. If the tunable <var>hw.mfi.mrsas_enable</var> is set to 1, then the driver will reduce its probe priority to allow <code>mrsas</code> to attach to the card instead of <code>mfi</code>.</p>
<p><code>mfi</code> does not provide ATA TRIM support. Refer to <code>mrsas</code> if TRIM support is required.</p> <h2>HARDWARE</h2>
<p>The <code>mfi</code> driver supports the following hardware:</p>

<ul> <li>LSI MegaRAID SAS 1078</li> <li>LSI MegaRAID SAS 8408E</li> <li>LSI MegaRAID SAS 8480E</li> <li>LSI MegaRAID SAS 9240</li> <li>LSI MegaRAID SAS 9260</li> <li>Dell PERC5</li> <li>Dell PERC6</li> <li>IBM ServeRAID M1015 SAS/SATA</li> <li>IBM ServeRAID M1115 SAS/SATA</li> <li>IBM ServeRAID M5015 SAS/SATA</li> <li>IBM ServeRAID M5110 SAS/SATA</li> <li>IBM ServeRAID-MR10i</li> <li>Intel RAID Controller SRCSAS18E</li> <li>Intel RAID Controller SROMBSAS18E</li>
</ul> <h2>FILES</h2>
<dl> 
<dt>/dev/mfid?</dt> 
<dd>array/logical disk interface</dd> 
<dt>/dev/mfi?</dt> 
<dd>management interface</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>mfid%d: Unable to delete busy device</dt> 
<dd>An attempt was made to remove a mounted volume.</dd>
</dl> <h2>SEE ALSO</h2>
<p>amr(4), pci(4), mfiutil(8)</p> <h2>HISTORY</h2>
<p>The <code>mfi</code> driver first appeared in FreeBSD 6.1.</p> <h2>AUTHORS</h2>
<p>The <code>mfi</code> driver and this manual page were written by Scott Long &lt;<a href="mailto:scottl@FreeBSD.org">scottl@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The driver does not support big-endian architectures at this time.</p>
