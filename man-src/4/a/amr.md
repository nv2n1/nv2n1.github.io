---
title: "amr(4)"
name: "amr"
section: "4"
letter: "a"
url: "/docs/linux/man/4-amr/"
description: "amr – MegaRAID SCSI/ATA/SATA RAID driver"
---

<p><code>amr</code> – MegaRAID SCSI/ATA/SATA RAID driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device pci device scbus device amr</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>amr_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>amr</code> driver provides support for LSI Logic MegaRAID SCSI, ATA and SATA RAID controllers and legacy American Megatrends MegaRAID SCSI RAID controllers, including models relabeled and sold by Dell and Hewlett-Packard.</p>
<p>LSI MegaRAID SAS controllers are supported by mfi(4) and will not work with this driver.</p> <h2>HARDWARE</h2>
<p>Controllers supported by the <code>amr</code> driver include:</p>

<ul> <li>MegaRAID SATA 150-4</li> <li>MegaRAID SATA 150-6</li> <li>MegaRAID SATA 300-4X</li> <li>MegaRAID SATA 300-8X</li> <li>MegaRAID SCSI 320-1E</li> <li>MegaRAID SCSI 320-2E</li> <li>MegaRAID SCSI 320-4E</li> <li>MegaRAID SCSI 320-0X</li> <li>MegaRAID SCSI 320-2X</li> <li>MegaRAID SCSI 320-4X</li> <li>MegaRAID SCSI 320-0</li> <li>MegaRAID SCSI 320-1</li> <li>MegaRAID SCSI 320-2</li> <li>MegaRAID SCSI 320-4</li> <li>MegaRAID Series 418</li> <li>MegaRAID i4 133 RAID</li> <li>MegaRAID Elite 1500 (Series 467)</li> <li>MegaRAID Elite 1600 (Series 493)</li> <li>MegaRAID Elite 1650 (Series 4xx)</li> <li>MegaRAID Enterprise 1200 (Series 428)</li> <li>MegaRAID Enterprise 1300 (Series 434)</li> <li>MegaRAID Enterprise 1400 (Series 438)</li> <li>MegaRAID Enterprise 1500 (Series 467)</li> <li>MegaRAID Enterprise 1600 (Series 471)</li> <li>MegaRAID Express 100 (Series 466WS)</li> <li>MegaRAID Express 200 (Series 466)</li> <li>MegaRAID Express 300 (Series 490)</li> <li>MegaRAID Express 500 (Series 475)</li> <li>Dell PERC</li> <li>Dell PERC 2/SC</li> <li>Dell PERC 2/DC</li> <li>Dell PERC 3/DCL</li> <li>Dell PERC 3/QC</li> <li>Dell PERC 4/DC</li> <li>Dell PERC 4/IM</li> <li>Dell PERC 4/SC</li> <li>Dell PERC 4/Di</li> <li>Dell PERC 4e/DC</li> <li>Dell PERC 4e/Di</li> <li>Dell PERC 4e/Si</li> <li>Dell PERC 4ei</li> <li>HP NetRAID-1/Si</li> <li>HP NetRAID-3/Si (D4943A)</li> <li>HP Embedded NetRAID</li> <li>Intel RAID Controller SRCS16</li> <li>Intel RAID Controller SRCU42X</li>
</ul> <h2>DIAGNOSTICS</h2> <h3>Driver initialisation/shutdown phase</h3>
<dl> 
<dt>amr%d: memory window not available</dt> 
 
<dt>amr%d: I/O window not available</dt> 
<dd> <p>The PCI BIOS did not allocate resources necessary for the correct operation of the controller. The driver cannot attach to this controller.</p> </dd> 
<dt>amr%d: busmaster bit not set, enabling</dt> 
<dd> <p>The PCI BIOS did not enable busmaster DMA, which is required for the correct operation of the controller. The driver has enabled this bit and initialisation will proceed.</p> </dd> 
<dt>amr%d: can't allocate register window</dt> 
 
<dt>amr%d: can't allocate interrupt</dt> 
 
<dt>amr%d: can't set up interrupt</dt> 
 
<dt>amr%d: can't allocate parent DMA tag</dt> 
 
<dt>amr%d: can't allocate buffer DMA tag</dt> 
 
<dt>amr%d: can't allocate scatter/gather DMA tag</dt> 
 
<dt>amr%d: can't allocate s/g table</dt> 
 
<dt>amr%d: can't allocate mailbox tag</dt> 
 
<dt>amr%d: can't allocate mailbox memory</dt> 
<dd> <p>A resource allocation error occurred while initialising the driver; initialisation has failed and the driver will not attach to this controller.</p> </dd> 
<dt>amr%d: can't obtain configuration data from controller</dt> 
 
<dt>amr%d: can't obtain product data from controller</dt> 
<dd> <p>The driver was unable to obtain vital configuration data from the controller. Initialisation has failed and the driver will not attach to this controller.</p> </dd> 
<dt>amr%d: can't establish configuration hook</dt> 
 
<dt>amr%d: can't scan controller for drives</dt> 
<dd> <p>The scan for logical drives managed by the controller failed. No drives will be attached.</p> </dd> 
<dt>amr%d: device_add_child failed</dt> 
 
<dt>amr%d: bus_generic_attach returned %d</dt> 
<dd> <p>Creation of the logical drive instances failed; attachment of one or more logical drives may have been aborted.</p> </dd> 
<dt>amr%d: flushing cache...</dt> 
<dd> <p>The controller cache is being flushed prior to shutdown or detach.</p> </dd>
</dl> <h3>Operational diagnostics</h3>
<dl> 
<dt>amr%d: I/O beyond end of unit (%u,%d &gt; %u)</dt> 
<dd> <p>A partitioning error or disk corruption has caused an I/O request beyond the end of the logical drive. This may also occur if FlexRAID Virtual Sizing is enabled and an I/O operation is attempted on a portion of the virtual drive beyond the actual capacity available.</p> </dd> 
<dt>amr%d: polled command timeout</dt> 
<dd> <p>An initialisation command timed out. The initialisation process may fail as a result.</p> </dd> 
<dt>amr%d: bad slot %d completed</dt> 
<dd> <p>The controller reported completion of a command that the driver did not issue. This may result in data corruption, and suggests a hardware or firmware problem with the system or controller.</p> </dd> 
<dt>amr%d: I/O error - %x</dt> 
<dd> <p>An I/O error has occurred.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>cd(4), da(4), mfi(4), sa(4), scsi(4)</p> <h2>AUTHORS</h2>
<p>The <code>amr</code> driver was written by Mike Smith &lt;<a href="mailto:msmith@FreeBSD.org">msmith@FreeBSD.org</a>&gt;.</p>
<p>This manual page was written by Mike Smith &lt;<a href="mailto:msmith@FreeBSD.org">msmith@FreeBSD.org</a>&gt; and Jeroen Ruigrok van der Werven &lt;<a href="mailto:asmodai@FreeBSD.org">asmodai@FreeBSD.org</a>&gt;.</p>
