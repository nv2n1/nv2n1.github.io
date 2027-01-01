---
title: "aac(4)"
name: "aac"
section: "4"
letter: "a"
url: "/docs/linux/man/4-aac/"
description: "aac – Adaptec AdvancedRAID Controller driver"
---

<p><code>aac</code> – Adaptec AdvancedRAID Controller driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device pci device aac device aacp</p><p>To compile in debugging code: options AAC_DEBUG=N</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>aac_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>aac</code> driver provides support for the Adaptec AAC family of SCSI Ultra2, Ultra160, and Ultra320, SATA and SAS RAID controllers.</p>
<p>Access to RAID containers is available via the /dev/aacd? device nodes. The <code>aacp</code> device enables the SCSI pass-thru interface and allows devices connected to the card such as CD-ROMs to be available via the CAM scsi(4) subsystem. Note that not all cards allow this interface to be enabled.</p>
<p>The /dev/aac? device nodes provide access to the management interface of the controller. One node exists per installed card. The aliases /dev/afa? and /dev/hpn? exist for compatibility with the Dell and HP versions of management tools, respectively. If the kernel is compiled with the <code>COMPAT_LINUX</code> option, or the aac_linux.ko and linux.ko modules are loaded, the Linux-compatible <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) interface for the management device will be enabled and will allow Linux-based management applications to control the card.</p> <h2>HARDWARE</h2>
<p>Controllers supported by the <code>aac</code> driver include:</p>

<ul> <li>Adaptec AAC-364</li> <li>Adaptec RAID 2045</li> <li>Adaptec RAID 2405</li> <li>Adaptec RAID 2445</li> <li>Adaptec RAID 2805</li> <li>Adaptec RAID 3085</li> <li>Adaptec RAID 31205</li> <li>Adaptec RAID 31605</li> <li>Adaptec RAID 5085</li> <li>Adaptec RAID 51205</li> <li>Adaptec RAID 51245</li> <li>Adaptec RAID 51605</li> <li>Adaptec RAID 51645</li> <li>Adaptec RAID 52445</li> <li>Adaptec RAID 5405</li> <li>Adaptec RAID 5445</li> <li>Adaptec RAID 5805</li> <li>Adaptec SAS RAID 3405</li> <li>Adaptec SAS RAID 3805</li> <li>Adaptec SAS RAID 4000SAS</li> <li>Adaptec SAS RAID 4005SAS</li> <li>Adaptec SAS RAID 4800SAS</li> <li>Adaptec SAS RAID 4805SAS</li> <li>Adaptec SATA RAID 2020SA ZCR</li> <li>Adaptec SATA RAID 2025SA ZCR</li> <li>Adaptec SATA RAID 2026ZCR</li> <li>Adaptec SATA RAID 2410SA</li> <li>Adaptec SATA RAID 2420SA</li> <li>Adaptec SATA RAID 2610SA</li> <li>Adaptec SATA RAID 2620SA</li> <li>Adaptec SATA RAID 2810SA</li> <li>Adaptec SATA RAID 2820SA</li> <li>Adaptec SATA RAID 21610SA</li> <li>Adaptec SCSI RAID 2020ZCR</li> <li>Adaptec SCSI RAID 2025ZCR</li> <li>Adaptec SCSI RAID 2120S</li> <li>Adaptec SCSI RAID 2130S</li> <li>Adaptec SCSI RAID 2130SLP</li> <li>Adaptec SCSI RAID 2230SLP</li> <li>Adaptec SCSI RAID 2200S</li> <li>Adaptec SCSI RAID 2240S</li> <li>Adaptec SCSI RAID 3230S</li> <li>Adaptec SCSI RAID 3240S</li> <li>Adaptec SCSI RAID 5400S</li> <li>Dell CERC SATA RAID 2</li> <li>Dell PERC 2/Si</li> <li>Dell PERC 2/QC</li> <li>Dell PERC 3/Si</li> <li>Dell PERC 3/Di</li> <li>Dell PERC 320/DC</li> <li>HP ML110 G2 (Adaptec SATA RAID 2610SA)</li> <li>HP NetRAID 4M</li> <li>IBM ServeRAID 8i</li> <li>IBM ServeRAID 8k</li> <li>IBM ServeRAID 8s</li> <li>ICP RAID ICP5045BL</li> <li>ICP RAID ICP5085BL</li> <li>ICP RAID ICP5085SL</li> <li>ICP RAID ICP5125BR</li> <li>ICP RAID ICP5125SL</li> <li>ICP RAID ICP5165BR</li> <li>ICP RAID ICP5165SL</li> <li>ICP RAID ICP5445SL</li> <li>ICP RAID ICP5805BL</li> <li>ICP RAID ICP5805SL</li> <li>ICP ICP5085BR SAS RAID</li> <li>ICP ICP9085LI SAS RAID</li> <li>ICP ICP9047MA SATA RAID</li> <li>ICP ICP9067MA SATA RAID</li> <li>ICP ICP9087MA SATA RAID</li> <li>ICP ICP9014RO SCSI RAID</li> <li>ICP ICP9024RO SCSI RAID</li> <li>Legend S220</li> <li>Legend S230</li> <li>Sun STK RAID REM</li> <li>Sun STK RAID EM</li> <li>SG-XPCIESAS-R-IN</li> <li>SG-XPCIESAS-R-EX</li> <li>AOC-USAS-S4i</li> <li>AOC-USAS-S8i</li> <li>AOC-USAS-S4iR</li> <li>AOC-USAS-S8iR</li> <li>AOC-USAS-S8i-LP</li> <li>AOC-USAS-S8iR-LP</li>
</ul> <h2>FILES</h2>
<dl> 
<dt>/dev/aac?</dt> 
<dd>aac management interface</dd> 
<dt>/dev/aacd?</dt> 
<dd>disk/container interface</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Compiling with <code>AAC_DEBUG</code> set to a number between 0 and 3 will enable increasingly verbose debug messages.</p>
<p>The adapter can send status and alert messages asynchronously to the driver. These messages are printed on the system console, and are also queued for retrieval by a management application.</p> <h2>SEE ALSO</h2>
<p>kld(4), linux(4), scsi(4), kldload(8)</p> <h2>HISTORY</h2>
<p>The <code>aac</code> driver first appeared in FreeBSD 4.3.</p> <h2>AUTHORS</h2>
<p>Mike Smith &lt;<a href="mailto:msmith@FreeBSD.org">msmith@FreeBSD.org</a>&gt; <br/> Scott Long &lt;<a href="mailto:scottl@FreeBSD.org">scottl@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>This driver is not compatible with Dell controllers that have version 1.x firmware. The firmware version is the same as the kernel version printed in the BIOS POST and driver attach messages.</p>
<p>The controller is not actually paused on suspend/resume.</p>
