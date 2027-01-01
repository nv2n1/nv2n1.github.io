---
title: "acpi_video(4)"
name: "acpi_video"
section: "4"
letter: "a"
url: "/docs/linux/man/4-acpi_video/"
description: "acpi_video – ACPI Video Extensions driver"
---

<p><code>acpi_video</code> – ACPI Video Extensions driver</p> <h2>SYNOPSIS</h2>
<pre><code>device acpi_video</code></pre><h2>DESCRIPTION</h2>
<p>This driver uses the ACPI Video Extensions to control display switching and backlight brightness. The availability of the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables depends on the functions offered by the host's ACPI implementation.</p> <h2>SYSCTL VARIABLES</h2>
<p>The following sysctls are currently implemented, where ⟨<var>device</var>⟩ is <var>crt</var>, <var>lcd</var>, or <var>tv</var>:</p>
<dl> 
<dt><var>hw.acpi.video.</var>⟨<var>device</var>⟩<var>.active</var></dt> 
<dd>Current state of the output device.</dd> 
<dt><var>hw.acpi.video.</var>⟨<var>device</var>⟩<var>.levels</var></dt> 
<dd>List of supported brightness levels.</dd> 
<dt><var>hw.acpi.video.</var>⟨<var>device</var>⟩<var>.brightness</var></dt> 
<dd>Current brightness level of the device.</dd> 
<dt><var>hw.acpi.video.</var>⟨<var>device</var>⟩<var>.fullpower</var></dt> 
<dd>Preset brightness level to be used in full power mode.</dd> 
<dt><var>hw.acpi.video.</var>⟨<var>device</var>⟩<var>.economy</var></dt> 
<dd>Preset brightness level to be used in economy mode.</dd>
</dl>
<p>Defaults for these variables can be set in <a href="/docs/linux/man/5-sysctl-conf/">sysctl.conf</a>(5), which is parsed at boot-time.</p> <h2>SEE ALSO</h2>
<p>acpi(4), <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5), <a href="/docs/linux/man/5-sysctl-conf/">sysctl.conf</a>(5), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>acpi_video</code> driver first appeared in FreeBSD 5.3.</p> <h2>AUTHORS</h2>
<p>The <code>acpi_video</code> driver was written by Taku YAMAMOTO &lt;<a href="mailto:taku@cent.saitama-u.ac.jp">taku@cent.saitama-u.ac.jp</a>&gt;. This manual page was written by Mark Santcroos &lt;<a href="mailto:marks@ripe.net">marks@ripe.net</a>&gt;.</p> <h2>BUGS</h2>
<p>Some systems only perform output switching via SMM even though they export the proper information via ACPI. On such systems, the proper hotkeys or OEM driver (for example, acpi_toshiba(4)) must be used instead.</p>
