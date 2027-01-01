---
title: "tws(4)"
name: "tws"
section: "4"
letter: "t"
url: "/docs/linux/man/4-tws/"
description: "tws – 3ware 9750 SATA+SAS 6Gb/s RAID controller card driver"
---

<p><code>tws</code> – 3ware 9750 SATA+SAS 6Gb/s RAID controller card driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device scbus device tws</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>tws_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>tws</code> driver provides support for LSI's 3ware 9750 SATA+SAS 6Gb/s RAID controller cards.</p>
<p>These controllers feature the LSISAS2108 6Gb/s SAS RAID-on-Chip (ROC) and are available in 4- and 8-port configurations, supports RAID levels 0, 1, 5, 6, 10, 50 and single disk, with 96 SATA and/or SAS hard drives and SSDs.</p>
<p>For further hardware information, see http://www.lsi.com/.</p> <h2>HARDWARE</h2>
<p>The <code>tws</code> driver supports the following SATA/SAS RAID controller:</p>

<ul> <li>LSI's 3ware SAS 9750 series</li>
</ul> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.tws.cam_depth</var></dt> 
<dd>The maximum queued CAM SIM requests for one controller. The default value is 256.</dd> 
<dt><var>hw.tws.enable_msi</var></dt> 
<dd>This tunable enables MSI support on the controller if set to a non-zero value. The default value is 0.</dd> 
<dt><var>hw.tws.queue_depth</var></dt> 
<dd>The maximum queued requests for one controller.</dd> 
<dt><var>hw.tws.use_32bit_sgls</var></dt> 
<dd>Limit the driver to use only 32-bit SG elements regardless whether the operating system is running in 64-bit mode. The default value is 0.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/da?</dt> 
<dd>array/logical disk interface</dd> 
<dt>/dev/tws?</dt> 
<dd>management interface</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Whenever the driver encounters a command failure, it prints out an error code in the format: &quot;<code>ERROR: (&lt;error source&gt;: &lt;error code&gt;):</code>&quot;, followed by a text description of the error. There are other error messages and warnings that the driver prints out, depending on the kinds of errors that it encounters. If the driver is compiled with <code>TWS_DEBUG</code> defined, it prints out a whole bunch of debug messages.</p> <h2>SEE ALSO</h2>
<p>da(4), scsi(4)</p> <h2>AUTHORS</h2>
<p>The <code>tws</code> driver was written by Manjunath Ranganathaiah for LSI and this manual page was written by Xin LI &lt;<a href="mailto:delphij@FreeBSD.org">delphij@FreeBSD.org</a>&gt; for iXsystems, Inc.</p>
