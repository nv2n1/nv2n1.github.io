---
title: "dpt(4)"
name: "dpt"
section: "4"
letter: "d"
url: "/docs/linux/man/4-dpt/"
description: "dpt – DPT RAID Controller SCSI driver"
---

<p><code>dpt</code> – DPT RAID Controller SCSI driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device scbus device dpt</p><p>For one or more PCI cards: device pci</p><p>To allow PCI adapters to use memory mapped I/O if enabled: options DPT_ALLOW_MEMIO</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>dpt_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>dpt</code> driver supports DPT RAID SCSI controllers.</p>
<p>SmartRAID (PM3???) are &quot;Enterprise&quot; class cards, and SmartCache (PM2???) cards are in the &quot;Workstation&quot; class. The Gen 4 Smart Cache IV products were a re-issue of the Gen 3 utilizing upgraded (and cheaper to produce) silicon. The PM3334 (Smart RAID III) was not revamped as there was no upgraded silicon (68040 processor) and it was using the best DPT made. Note there has been customer confusion over the faster enterprise class card supported by this driver being an older generation. The Gen5 cards are supported by the asr(4) driver.</p> <h2>HARDWARE</h2>
<p>The <code>dpt</code> driver provides support for the following RAID adapters:</p>

<ul> <li>DPT Smart Cache Plus</li> <li>Smart Cache II (PM2?2?, PM2024/PM2124 [PCI]) (Gen2)</li> <li>Smart RAID II (PM3?2?, PM3021, PM3222)</li> <li>Smart Cache III (PM2?3?)</li> <li>Smart RAID III (PM3?3?, PM3334UW [PCI]) (Gen3)</li> <li>Smart Cache IV (PM2?4?, PM2044/PM2144 [PCI]) (Gen4)</li> <li>Smart RAID IV</li>
</ul> <h2>SEE ALSO</h2>
<p>asr(4), cd(4), ch(4), da(4), sa(4), scsi(4)</p> <h2>HISTORY</h2>
<p>The <code>dpt</code> driver first appeared in FreeBSD 2.2.6.</p> <h2>AUTHORS</h2>
<p>The <code>dpt</code> driver was written by Simon Shapiro and ported to the CAM SCSI system by Justin T. Gibbs.</p>
