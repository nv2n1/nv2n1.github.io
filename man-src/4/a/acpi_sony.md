---
title: "acpi_sony(4)"
name: "acpi_sony"
section: "4"
letter: "a"
url: "/docs/linux/man/4-acpi_sony/"
description: "acpi_sony – ACPI notebook controller driver for Sony laptops"
---

<p><code>acpi_sony</code> – ACPI notebook controller driver for Sony laptops</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device acpi_sony</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>acpi_sony_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acpi_sony</code> driver provides support for the notebook controller in Sony laptops. Note that not all features will work on all laptop models.</p> <h2>SYSCTLS</h2>
<p>The following sysctl nodes are currently implemented:</p>
<dl> 
<dt><var>dev.acpi_sony.0.brightness</var></dt> 
<dd>Current brightness level of the display.</dd> 
<dt><var>dev.acpi_sony.0.brightness_default</var></dt> 
<dd>Default brightness level of the display (survives reboot).</dd> 
<dt><var>dev.acpi_sony.0.contrast</var></dt> 
<dd>Current contrast level of the display.</dd> 
<dt><var>dev.acpi_sony.0.bass_gain</var></dt> 
<dd>Enable or disable the Bass Gain feature.</dd> 
<dt><var>dev.acpi_sony.0.cdp</var></dt> 
<dd>Turns the CD power on or off.</dd> 
<dt><var>dev.acpi_sony.0.azp</var></dt> 
<dd>Turns the audio power on or off.</dd> 
<dt><var>dev.acpi_sony.0.lnp</var></dt> 
<dd>Turns the wired network interface power on or off.</dd>
</dl> <h2>SEE ALSO</h2>
<p>acpi(4), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>acpi_sony</code> driver first appeared in FreeBSD 6.0.</p> <h2>AUTHORS</h2>
<p>The <code>acpi_sony</code> driver was written by Takanori Watanabe &lt;<a href="mailto:takawata@FreeBSD.org">takawata@FreeBSD.org</a>&gt;.</p>
