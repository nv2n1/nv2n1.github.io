---
title: "acpi_asus(4)"
name: "acpi_asus"
section: "4"
letter: "a"
url: "/docs/linux/man/4-acpi_asus/"
description: "acpi_asus – Asus Laptop Extras"
---

<p><code>acpi_asus</code> – Asus Laptop Extras</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device acpi_asus</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>acpi_asus_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acpi_asus</code> driver provides support for the extra ACPI-controlled gadgets, such as hotkeys and leds, found on recent Asus (and Medion) laptops. It allows one to use the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) interface to manipulate the brightness of the LCD panel and the display output state. Hotkey events are passed to devd(8) for easy handling in userspace with the default configuration in /etc/devd/asus.conf.</p>
<p>Currently, the following Asus laptops are fully supported:</p>

<ul> <li>xxN</li> <li>A1x</li> <li>A2x</li> <li>A3N</li> <li>A4D</li> <li>A6VM</li> <li>D1x</li> <li>J1x</li> <li>L2B</li> <li>L2D</li> <li>L2E</li> <li>L3C</li> <li>L3D</li> <li>L3H</li> <li>L4E</li> <li>L4R</li> <li>L5x</li> <li>L8x</li> <li>M1A</li> <li>M2E</li> <li>M6N</li> <li>M6R</li> <li>S1x</li> <li>S2x</li> <li>V6V</li> <li>W5A</li> <li>Eee PC</li>
</ul>
<p>Additionally, <code>acpi_asus</code> also supports the Asus-compatible <i>ATK0100</i> interface found in <i>Samsung P30/P35</i> laptops.</p> <h2>SYSCTL VARIABLES</h2>
<p>The following sysctls are currently implemented:</p>
<dl> 
<dt><var>hw.acpi.asus.lcd_brightness</var></dt> 
<dd>Makes the LCD backlight brighter or dimmer (higher values are brighter).</dd> 
<dt><var>hw.acpi.asus.lcd_backlight</var></dt> 
<dd>Turns the LCD backlight on or off.</dd> 
<dt><var>hw.acpi.asus.video_output</var></dt> 
<dd>Sets the active display to use according to a bitwise OR of the following:  <dl> 
<dt><code>0</code></dt> 
<dd>No display</dd> 
<dt><code>1</code></dt> 
<dd>LCD</dd> 
<dt><code>2</code></dt> 
<dd>CRT</dd> 
<dt><code>4</code></dt> 
<dd>TV-Out</dd> </dl> <p>Some models also support video switching via the generic acpi_video(4) driver. Most models do not, however.</p> </dd>
</dl>
<p>Defaults for these variables can be set in <a href="/docs/linux/man/5-sysctl-conf/">sysctl.conf</a>(5), which is parsed at boot-time.</p> <h2>SEE ALSO</h2>
<p>acpi(4), acpi_asus_wmi(4), acpi_video(4), <a href="/docs/linux/man/5-sysctl-conf/">sysctl.conf</a>(5), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p>
<p><cite>The acpi4asus Project, <a href="http://sourceforge.net/projects/acpi4asus/">http://sourceforge.net/projects/acpi4asus/</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>acpi_asus</code> driver first appeared in FreeBSD 5.3.</p> <h2>AUTHORS</h2>
<p>The <code>acpi_asus</code> driver and this manual page were written by Philip Paeps &lt;<a href="mailto:philip@FreeBSD.org">philip@FreeBSD.org</a>&gt;.</p>
<p>Inspiration came from the <i>acpi4asus project</i> started by Julien Lerouge which maintains a driver implementing this functionality in the Linux kernel.</p>
