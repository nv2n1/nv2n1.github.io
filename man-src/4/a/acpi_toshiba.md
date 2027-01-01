---
title: "acpi_toshiba(4)"
name: "acpi_toshiba"
section: "4"
letter: "a"
url: "/docs/linux/man/4-acpi_toshiba/"
description: "acpi_toshiba – Toshiba HCI interface"
---

<p><code>acpi_toshiba</code> – Toshiba HCI interface</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device acpi_toshiba</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>acpi_toshiba_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>HCI is Toshiba's <i>Hardware Control Interface</i> which is somewhat uniform across their models. The <code>acpi_toshiba</code> driver allows the user to manipulate HCI-controlled hardware using a number of <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables.</p> <h2>SYSCTL VARIABLES</h2>
<p>The following sysctls are currently implemented:</p>
<dl> 
<dt><var>hw.acpi.toshiba.force_fan</var></dt> 
<dd>Causes active cooling to be forcibly enabled (‘<code>1</code>’) or disabled (‘<code>0</code>’) regardless of the current temperature.</dd> 
<dt><var>hw.acpi.toshiba.video_output</var></dt> 
<dd>Sets the active display to use according to a bitwise OR of the following:  <dl> 
<dt><code>0</code></dt> 
<dd>No display</dd> 
<dt><code>1</code></dt> 
<dd>LCD</dd> 
<dt><code>2</code></dt> 
<dd>CRT</dd> 
<dt><code>4</code></dt> 
<dd>TV-Out</dd> </dl> <p>Only some systems (i.e., the Libretto L5) support video switching via this hardware-specific driver. Use the acpi_video(4) driver for generic video output support.</p> </dd> 
<dt><var>hw.acpi.toshiba.lcd_brightness</var></dt> 
<dd>Makes the LCD backlight brighter or dimmer (higher values are brighter).</dd> 
<dt><var>hw.acpi.toshiba.lcd_backlight</var></dt> 
<dd>Turns the LCD backlight on and off.</dd> 
<dt><var>hw.acpi.toshiba.cpu_speed</var></dt> 
<dd>Sets the CPU speed to the specified speed. This provides functionality similar to the <var>hw.acpi.cpu.throttle_state</var> variable. Higher sysctl values mean lower CPU speeds.</dd>
</dl>
<p>Defaults for these variables can be set in <a href="/docs/linux/man/5-sysctl-conf/">sysctl.conf</a>(5), which is parsed at boot-time.</p> <h2>LOADER TUNABLES</h2>
<p>The <var>hw.acpi.toshiba.enable_fn_keys</var> tunable enables or disables the function keys on the keyboard. Function keys are enabled by default.</p>
<p>This behaviour can be changed at the loader(8) prompt or in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p> <h2>SEE ALSO</h2>
<p>acpi(4), acpi_video(4), <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5), <a href="/docs/linux/man/5-sysctl-conf/">sysctl.conf</a>(5), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>acpi_toshiba</code> driver first appeared in FreeBSD 5.1.</p> <h2>AUTHORS</h2>
<p>The <code>acpi_toshiba</code> driver was written by Hiroyuki Aizu &lt;<a href="mailto:aizu@navi.org">aizu@navi.org</a>&gt;. This manual page was written by Philip Paeps &lt;<a href="mailto:philip@FreeBSD.org">philip@FreeBSD.org</a>&gt;.</p>
