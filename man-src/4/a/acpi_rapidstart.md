---
title: "acpi_rapidstart(4)"
name: "acpi_rapidstart"
section: "4"
letter: "a"
url: "/docs/linux/man/4-acpi_rapidstart/"
description: "acpi_rapidstart – Intel rapid start technology ACPI driver"
---

<p><code>acpi_rapidstart</code> – Intel rapid start technology ACPI driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device acpi_rapidstart</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>acpi_rapidstart_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acpi_rapidstart</code> driver provides support for Intel Rapid Start technology ACPI device interface. Note that this is only for the ACPI device interface. This has _CID PNP0C02 so it should be loaded at boot time to avoid attaching to the acpi_sysresource driver.</p> <h2>SYSCTLS</h2>
<p>The following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) nodes are currently implemented:</p>
<dl> 
<dt><var>dev.acpi_rapidstart.0.ffs</var></dt> 
<dd>Rapid start flag. It is a bitwise OR of the following:  <dl> 
<dt><code>1</code></dt> 
<dd>Enter Fast Flash Standby in RTC wake.</dd> 
<dt><code>2</code></dt> 
<dd>Enter Fast Flash Standby in Critical Battery Wake enable</dd> </dl> </dd> 
<dt><var>dev.acpi_rapidstart.0.ftv</var></dt> 
<dd>Fast Flash Standby timer value in minutes.</dd>
</dl> <h2>SEE ALSO</h2>
<p>acpi(4), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>acpi_rapidstart</code> driver first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>The <code>acpi_rapidstart</code> driver was written by Takanori Watanabe &lt;<a href="mailto:takawata@FreeBSD.org">takawata@FreeBSD.org</a>&gt;.</p>
