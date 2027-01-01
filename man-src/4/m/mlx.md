---
title: "mlx(4)"
name: "mlx"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mlx/"
description: "mlx – Mylex DAC-family RAID driver"
---

<p><code>mlx</code> – Mylex DAC-family RAID driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device pci device mlx</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>mlx_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mlx</code> driver provides support for Mylex DAC-family PCI to SCSI RAID controllers, including versions relabeled by Digital/Compaq.</p> <h2>HARDWARE</h2>
<p>Controllers supported by the <code>mlx</code> driver include:</p>

<ul> <li>Mylex DAC960P</li> <li>Mylex DAC960PD / DEC KZPSC (Fast Wide)</li> <li>Mylex DAC960PDU</li> <li>Mylex DAC960PL</li> <li>Mylex DAC960PJ</li> <li>Mylex DAC960PG</li> <li>Mylex DAC960PU / DEC PZPAC (Ultra Wide)</li> <li>Mylex AcceleRAID 150 (DAC960PRL)</li> <li>Mylex AcceleRAID 250 (DAC960PTL1)</li> <li>Mylex eXtremeRAID 1100 (DAC1164P)</li> <li>RAIDarray 230 controllers, aka the Ultra-SCSI DEC KZPAC-AA (1-ch, 4MB cache), KZPAC-CA (3-ch, 4MB), KZPAC-CB (3-ch, 8MB cache)</li>
</ul>
<p>All major firmware revisions (2.x, 3.x, 4.x and 5.x) are supported, however it is always advisable to upgrade to the most recent firmware available for the controller.</p>
<p>Compatible Mylex controllers not listed should work, but have not been verified.</p> <h2>DIAGNOSTICS</h2> <h3>Controller initialisation phase</h3>
<dl> 
<dt>mlx%d: controller initialisation in progress...</dt> 
 
<dt>mlx%d: initialisation complete</dt> 
<dd> <p>The controller firmware is performing/has completed initialisation.</p> </dd> 
<dt>mlx%d: physical drive %d:%d not responding</dt> 
<dd> <p>The drive at channel:target is not responding; it may have failed or been removed.</p> </dd> 
<dt>mlx%d: spinning up drives...</dt> 
<dd> <p>Drive startup is in progress; this may take several minutes.</p> </dd> 
<dt>mlx%d: configuration checksum error</dt> 
<dd> <p>The array configuration has become corrupted.</p> </dd> 
<dt>mlx%d: mirror race recovery in progress</dt> 
 
<dt>mlx%d: mirror race on a critical system drive</dt> 
 
<dt>mlx%d: mirror race recovery failed</dt> 
<dd> <p>These error codes are undocumented.</p> </dd> 
<dt>mlx%d: physical drive %d:%d COD mismatch</dt> 
<dd> <p>Configuration data on the drive at channel:target does not match the rest of the array.</p> </dd> 
<dt>mlx%d: system drive installation aborted</dt> 
<dd> <p>Errors occurred preventing one or more system drives from being configured.</p> </dd> 
<dt>mlx%d: new controller configuration found</dt> 
<dd> <p>The controller has detected a configuration on disk which supersedes the configuration in its nonvolatile memory. It will reset and come up with the new configuration.</p> </dd> 
<dt>mlx%d: FATAL MEMORY PARITY ERROR</dt> 
<dd> <p>Firmware detected a fatal memory error; the driver will not attempt to attach to this controller.</p> </dd> 
<dt>mlx%d: unknown firmware initialisation error %x:%x:%x</dt> 
<dd> <p>An unknown error occurred during initialisation; it will be ignored.</p> </dd>
</dl> <h3>Driver initialisation/shutdown phase:</h3>
<dl> 
<dt>mlx%d: can't allocate scatter/gather DMA tag</dt> 
 
<dt>mlx%d: can't allocate buffer DMA tag</dt> 
 
<dt>mlx%d: can't allocate s/g table</dt> 
 
<dt>mlx%d: can't make initial s/g list mapping</dt> 
 
<dt>mlx%d: can't make permanent s/g list mapping</dt> 
 
<dt>mlx%d: can't allocate interrupt</dt> 
 
<dt>mlx%d: can't set up interrupt</dt> 
<dd> <p>A resource allocation error occurred while initialising the driver; initialisation has failed and the driver will not attach to this controller.</p> </dd> 
<dt>mlx%d: error fetching drive status</dt> 
<dd> <p>The current status of all system drives could not be fetched; attachment of system drives will be aborted.</p> </dd> 
<dt>mlx%d: device_add_child failed</dt> 
 
<dt>mlx%d: bus_generic_attach returned %d</dt> 
<dd> <p>Creation of the system drive instances failed; attachment of one or more system drives may have been aborted.</p> </dd> 
<dt>mlxd%d: detaching...</dt> 
<dd> <p>The indicated system drive is being detached.</p> </dd> 
<dt>mlxd%d: still open, can't detach</dt> 
<dd> <p>The indicated system drive is still open or mounted; the controller cannot be detached.</p> </dd> 
<dt>mlx%d: flushing cache...</dt> 
<dd> <p>The controller cache is being flushed prior to detach or shutdown.</p> </dd>
</dl> <h3>Operational diagnostics:</h3>
<dl> 
<dt>mlx%d: ENQUIRY failed - %s</dt> 
 
<dt>mlx%d: ENQUIRY2 failed</dt> 
 
<dt>mlx%d: ENQUIRY_OLD failed</dt> 
 
<dt>mlx%d: FLUSH failed - %s</dt> 
 
<dt>mlx%d: CHECK ASYNC failed - %s</dt> 
 
<dt>mlx%d: REBUILD ASYNC failed - %s</dt> 
 
<dt>mlx%d: command failed - %s</dt> 
<dd> <p>The controller rejected a command for the reason given.</p> </dd> 
<dt>mlx%d: I/O beyond end of unit (%u,%d &gt; %u)</dt> 
 
<dt>mlx%d: I/O error - %s</dt> 
<dd> <p>An I/O error was reported by the controller.</p> </dd> 
<dt>mlx%d: periodic enquiry failed - %s</dt> 
<dd> <p>An attempt to poll the controller for status failed for the reason given.</p> </dd> 
<dt>mlx%d: mlx_periodic_enquiry: unknown command %x</dt> 
<dd> <p>The periodic status poll has issued a command which has become corrupted.</p> </dd> 
<dt>mlxd%d: drive offline</dt> 
 
<dt>mlxd%d: drive online</dt> 
 
<dt>mlxd%d: drive critical</dt> 
<dd> <p>The system disk indicated has changed state.</p> </dd> 
<dt>mlx%d: physical drive %d:%d reset</dt> 
 
<dt>mlx%d: physical drive %d:%d killed %s</dt> 
 
<dt>mlx%d: physical drive %d:%d error log: sense = %d asc = %x asq = %x</dt> 
 
<dt>mlx%d: info %4D csi %4D</dt> 
<dd> <p>The drive at channel:target has been reset, killed for the given reason, or experienced a SCSI error.</p> </dd> 
<dt>mlx%d: unknown log message type %x</dt> 
 
<dt>mlx%d: error reading message log - %s</dt> 
<dd> <p>An error occurred while trying to read the controller's message log.</p> </dd> 
<dt>mlxd%d: consistency check started</dt> 
 
<dt>mlx%d: consistency check completed</dt> 
<dd> <p>A user-initiated consistency check has started/completed.</p> </dd> 
<dt>mlx%d: drive rebuild started for %d:%d</dt> 
 
<dt>mlx%d: drive rebuild completed</dt> 
<dd> <p>A user-initiated physical drive rebuild has started/completed.</p> </dd> 
<dt>mlx%d: background check/rebuild operation started</dt> 
 
<dt>mlx%d: background check/rebuild operation completed</dt> 
<dd> <p>An automatic system drive consistency check or physical drive rebuild has started/completed.</p> </dd> 
<dt>mlx%d: channel %d pausing for %d seconds</dt> 
 
<dt>mlx%d: channel %d resuming</dt> 
 
<dt>mlx%d: pause command failed - %s</dt> 
 
<dt>mlx%d: pause failed for channel %d</dt> 
 
<dt>mlx%d: resume command failed - %s</dt> 
 
<dt>mlx%d: resume failed for channel %d</dt> 
<dd> <p>Controller/channel pause operation notification. (Channel pause is not currently supported on any controller.)</p> </dd> 
<dt>mlx%d: controller wedged (not taking commands)</dt> 
<dd> <p>The controller is not responding to attempts to submit new commands.</p> </dd> 
<dt>mlx%d: duplicate done event for slot %d</dt> 
 
<dt>mlx%d: done event for nonbusy slot %d</dt> 
<dd> <p>Corruption has occurred in either the controller's onboard list of commands or in the driver.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>mlxcontrol(8)</p> <h2>AUTHORS</h2>
<p>The <code>mlx</code> driver was written by Michael Smith &lt;<a href="mailto:msmith@FreeBSD.org">msmith@FreeBSD.org</a>&gt;.</p>
<p>This manual page was written by Jeroen Ruigrok van der Werven &lt;<a href="mailto:asmodai@FreeBSD.org">asmodai@FreeBSD.org</a>&gt; and Michael Smith &lt;<a href="mailto:msmith@FreeBSD.org">msmith@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The DEC KZPSC has insufficient flash ROM to hold any reasonably recent firmware. This has caused problems for this driver.</p>
<p>The driver does not yet support the version 6.x firmware as found in the AcceleRAID 352 and eXtremeRAID 2000 and 3000 products.</p>
