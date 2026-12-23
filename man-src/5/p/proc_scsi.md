---
title: "proc_scsi(5)"
name: "proc_scsi"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_scsi/"
description: "/proc/scsi/ – SCSI"
---

<p>/proc/scsi/ – SCSI</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/scsi/</i></dt> 
<dd>A directory with the <i>scsi</i> mid-level pseudo-file and various SCSI low-level driver directories, which contain a file for each SCSI host in this system, all of which give the status of some part of the SCSI IO subsystem. These files contain ASCII structures and are, therefore, readable with <b><a href="/docs/linux/man/1-cat/">cat</a></b>(1).</dd>
<dd>You can also write to some of the files to reconfigure the subsystem or switch certain features on or off.</dd></dl>
<dl> 
<dt><i>/proc/scsi/scsi</i></dt> 
<dd>This is a listing of all SCSI devices known to the kernel. The listing is similar to the one seen during bootup. scsi currently supports only the <i>add-single-device</i> command which allows root to add a hotplugged device to the list of known devices.</dd>
<dd>The command</dd> 
 
<dd><pre>echo 'scsi add-single-device 1 0 5 0' &gt; /proc/scsi/scsi
    </pre> </dd> 
 
<dd>will cause host scsi1 to scan on SCSI channel 0 for a device on ID 5 LUN 0. If there is already a device known on this address or the address is invalid, an error will be returned.</dd></dl>
<dl> 
<dt><i>/proc/scsi/</i>drivername<i>/</i></dt> 
<dd><i>drivername</i> can currently be NCR53c7xx, aha152x, aha1542, aha1740, aic7xxx, buslogic, eata_dma, eata_pio, fdomain, in2000, pas16, qlogic, scsi_debug, seagate, t128, u15-24f, ultrastore, or wd7000. These directories show up for all drivers that registered at least one SCSI HBA. Every directory contains one file per registered host. Every host-file is named after the number the host was assigned during initialization.</dd>
<dd>Reading these files will usually show driver and host configuration, statistics, and so on.</dd> 
 
<dd>Writing to these files allows different things on different hosts. For example, with the <i>latency</i> and <i>nolatency</i> commands, root can switch on and off command latency measurement code in the eata_dma driver. With the <i>lockup</i> and <i>unlock</i> commands, root can control bus lockups simulated by the scsi_debug driver.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
