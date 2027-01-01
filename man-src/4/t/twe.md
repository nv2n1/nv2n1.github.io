---
title: "twe(4)"
name: "twe"
section: "4"
letter: "t"
url: "/docs/linux/man/4-twe/"
description: "twe – 3ware 5000/6000/7000/8000 series PATA/SATA RAID adapter driver"
---

<p><code>twe</code> – 3ware 5000/6000/7000/8000 series PATA/SATA RAID adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device pci device twe</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>twe_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>twe</code> driver provides support for AMCC's 3ware 5000/6000/7000/8000 series PATA/SATA RAID adapters. These adapters were formerly known as “3ware Escalade”.</p>
<p>These devices support 2, 4, 8, or 12 ATA disk drives and provide RAID0 (striping) and RAID1 (mirroring) functionality.</p> <h2>HARDWARE</h2>
<p>The <code>twe</code> driver supports the following PATA/SATA RAID controllers:</p>

<ul> <li>AMCC's 3ware 5000 series</li> <li>AMCC's 3ware 6000 series</li> <li>AMCC's 3ware 7000-2</li> <li>AMCC's 3ware 7006-2</li> <li>AMCC's 3ware 7500-4LP</li> <li>AMCC's 3ware 7500-8</li> <li>AMCC's 3ware 7500-12</li> <li>AMCC's 3ware 7506-4LP</li> <li>AMCC's 3ware 7506-8</li> <li>AMCC's 3ware 7506-12</li> <li>AMCC's 3ware 8006-2LP</li> <li>AMCC's 3ware 8500-4LP</li> <li>AMCC's 3ware 8500-8</li> <li>AMCC's 3ware 8500-12</li> <li>AMCC's 3ware 8506-4LP</li> <li>AMCC's 3ware 8506-8</li> <li>AMCC's 3ware 8506-8MI</li> <li>AMCC's 3ware 8506-12</li> <li>AMCC's 3ware 8506-12MI</li>
</ul> <h2>DIAGNOSTICS</h2> <h3>Controller initialisation phase</h3>
<dl> 
<dt>twe%d: microcontroller not ready</dt> 
<dd> <p>The controller's onboard CPU is not reporting that it is ready; this may be due to either a board or system failure. Initialisation has failed.</p> </dd> 
<dt>twe%d: no attention interrupt</dt> 
 
<dt>twe%d: can't drain AEN queue</dt> 
 
<dt>twe%d: reset not reported</dt> 
 
<dt>twe%d: controller errors detected</dt> 
 
<dt>twe%d: can't drain response queue</dt> 
 
<dt>twe%d: reset %d failed, trying again</dt> 
<dd> <p>The controller is not responding correctly to the driver's attempts to reset and initialise it. This process is retried several times.</p> </dd> 
<dt>twe%d: can't initialise controller, giving up</dt> 
<dd> <p>Several attempts to reset and initialise the controller have failed; initialisation has failed and the driver will not attach to this controller.</p> </dd>
</dl> <h3>Driver initialisation/shutdown phase</h3>
<dl> 
<dt>twe%d: register window not available</dt> 
 
<dt>twe%d: can't allocate register window</dt> 
 
<dt>twe%d: can't allocate parent DMA tag</dt> 
 
<dt>twe%d: can't allocate interrupt</dt> 
 
<dt>twe%d: can't set up interrupt</dt> 
 
<dt>twe%d: can't establish configuration hook</dt> 
<dd> <p>A resource allocation error occurred while initialising the driver; initialisation has failed and the driver will not attach to this controller.</p> </dd> 
<dt>twe%d: can't detect attached units</dt> 
<dd> <p>Fetching the list of attached units failed; initialisation has failed.</p> </dd> 
<dt>twe%d: error fetching capacity for unit %d</dt> 
 
<dt>twe%d: error fetching state for unit %d</dt> 
 
<dt>twe%d: error fetching descriptor size for unit %d</dt> 
 
<dt>twe%d: error fetching descriptor for unit %d</dt> 
 
<dt>twe%d: device_add_child failed</dt> 
 
<dt>twe%d: bus_generic_attach returned %d</dt> 
<dd> <p>Creation of the disk devices failed, either due to communication problems with the adapter or due to resource shortage; attachment of one or more units may have been aborted.</p> </dd>
</dl> <h3>Operational phase</h3>
<dl> 
<dt>twe%d: command completed - %s</dt> 

</dl>
<p>A command was reported completed with a warning by the controller. The warning may be one of:</p>
<dl> 
<dt>redundant/inconsequential request ignored</dt> 
 
<dt>failed to write zeroes to LBA 0</dt> 
 
<dt>failed to profile TwinStor zones</dt> 

</dl>
<dl> 
<dt>twe%d: command failed - %s</dt> 

</dl>
<p>A command was reported as failed by the controller. The failure message may be one of:</p>
<dl> 
<dt>aborted due to system command or reconfiguration</dt> 
 
<dt>aborted</dt> 
 
<dt>access error</dt> 
 
<dt>access violation</dt> 
 
<dt>device failure</dt> 
 
<dt>controller error</dt> 
 
<dt>timed out</dt> 
 
<dt>invalid unit number</dt> 
 
<dt>unit not available</dt> 
 
<dt>undefined opcode</dt> 
 
<dt>request incompatible with unit</dt> 
 
<dt>invalid request</dt> 
 
<dt>firmware error, reset requested</dt> 
<dd> <p>The command will be returned to the operating system after a fatal error.</p> </dd>
</dl>
<dl> 
<dt>twe%d: command failed submission - controller wedged</dt> 
<dd> <p>A command could not be delivered to the controller because the controller is unresponsive.</p> </dd> 
<dt>twe%d: AEN: &lt;%s&gt;</dt> 

</dl>
<p>The controller has reported a change in status using an AEN (Asynchronous Event Notification). The following AENs may be reported:</p>
<dl> 
<dt>queue empty</dt> 
 
<dt>soft reset</dt> 
 
<dt>degraded mirror</dt> 
 
<dt>controller error</dt> 
 
<dt>rebuild fail</dt> 
 
<dt>rebuild done</dt> 
 
<dt>incomplete unit</dt> 
 
<dt>initialisation done</dt> 
 
<dt>unclean shutdown detected</dt> 
 
<dt>drive timeout</dt> 
 
<dt>drive error</dt> 
 
<dt>rebuild started</dt> 
 
<dt>aen queue full</dt> 
<dd> <p>AENs are also queued internally for use by management tools.</p> </dd>
</dl>
<dl> 
<dt>twe%d: error polling for signalled AENs</dt> 
<dd> <p>The controller has reported that one or more status messages are ready for the driver, but attempting to fetch one of these has returned an error.</p> </dd> 
<dt>twe%d: AEN queue overflow, lost AEN &lt;%s&gt;</dt> 
<dd> <p>A status message was retrieved from the controller, but there is no more room to queue it in the driver. The message is lost (but will be printed to the console).</p> </dd> 
<dt>twe%d: missing expected status bits %s</dt> 
 
<dt>twe%d: unexpected status bits %s</dt> 
<dd> <p>A check of the controller's status bits indicates an unexpected condition.</p> </dd> 
<dt>twe%d: host interrupt</dt> 
<dd> <p>The controller has signalled a host interrupt. This serves an unknown purpose and is ignored.</p> </dd> 
<dt>twe%d: command interrupt</dt> 
<dd> <p>The controller has signalled a command interrupt. This is not used, and will be disabled.</p> </dd> 
<dt>twe%d: controller reset in progress...</dt> 
<dd> <p>The controller is being reset by the driver. Typically this is done when the driver has determined that the controller is in an unrecoverable state.</p> </dd> 
<dt>twe%d: can't reset controller, giving up</dt> 
<dd> <p>The driver has given up on resetting the controller. No further I/O will be handled.</p> </dd> 
<dt>controller reset done, %d commands restarted</dt> 
<dd> <p>The controller was successfully reset, and outstanding commands were restarted.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>The <code>twe</code> driver and manual page were written by Michael Smith &lt;<a href="mailto:msmith@FreeBSD.org">msmith@FreeBSD.org</a>&gt;.</p>
<p>Extensive work done on the driver by Vinod Kashyap &lt;<a href="mailto:vkashyap@FreeBSD.org">vkashyap@FreeBSD.org</a>&gt; and Paul Saab &lt;<a href="mailto:ps@FreeBSD.org">ps@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The controller cannot handle I/O transfers that are not aligned to a 512-byte boundary. In order to support raw device access from user-space, the driver will perform alignment fixup on non-aligned data. This process is inefficient, and thus in order to obtain best performance user-space applications accessing the device should do so with aligned buffers.</p>
