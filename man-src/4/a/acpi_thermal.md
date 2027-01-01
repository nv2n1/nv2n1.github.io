---
title: "acpi_thermal(4)"
name: "acpi_thermal"
section: "4"
letter: "a"
url: "/docs/linux/man/4-acpi_thermal/"
description: "acpi_thermal – ACPI thermal management subsystem"
---

<p><code>acpi_thermal</code> – ACPI thermal management subsystem</p> <h2>SYNOPSIS</h2>
<pre><code>device acpi</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acpi_thermal</code> driver provides the thermal management features of the ACPI module. This driver has a <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) interface and a devd(8) notification interface. The sysctls export properties of each ACPI thermal zone object.</p>
<p>There can be multiple thermal zones in a system. For example, each CPU and the enclosure could all be separate thermal zones, each with its own setpoints and cooling devices. Thermal zones are numbered sequentially in the order they appear in the AML.</p>
<p>The <code>acpi_thermal</code> driver also activates the active cooling system according to each thermal zone's setpoints.</p> <h2>SYSCTL VARIABLES</h2>
<dl> 
<dt><var>hw.acpi.thermal.min_runtime</var></dt> 
<dd>Number of seconds to continue active cooling once started. A new active cooling level will not be selected until this interval expires.</dd> 
<dt><var>hw.acpi.thermal.polling_rate</var></dt> 
<dd>Number of seconds between polling the current temperature.</dd> 
<dt><var>hw.acpi.thermal.user_override</var></dt> 
<dd>If set to 1, allow user override of various setpoints (below). The original values for these settings are obtained from the BIOS and system overheating and possible damage could occur if changed. Default is 0 (no override).</dd> 
<dt><var>hw.acpi.thermal.tz%d.active</var></dt> 
<dd>Current active cooling system state. If this is non-negative, the appropriate _AC%d object is running. Set this value to the desired active cooling level to force the corresponding fan object to the appropriate level.</dd> 
<dt><var>hw.acpi.thermal.tz%d.passive_cooling</var></dt> 
<dd>If set to 1, passive cooling is enabled. It does cooling without fans using cpufreq(4) as the mechanism for controlling CPU speed. Default is enabled for tz0 where it is available.</dd> 
<dt><var>hw.acpi.thermal.tz%d.thermal_flags</var></dt> 
<dd>Current thermal zone status. These are bit-masked values.</dd> 
<dt><var>hw.acpi.thermal.tz%d.temperature</var></dt> 
<dd>Current temperature for this zone.</dd> 
<dt><var>hw.acpi.thermal.tz%d._PSV</var></dt> 
<dd>Temperature to start passive cooling by throttling down CPU, etc. This value can be overridden by the user.</dd> 
<dt><var>hw.acpi.thermal.tz%d._HOT</var></dt> 
<dd>Temperature to start critical suspend to disk (S4). This value can be overridden by the user.</dd> 
<dt><var>hw.acpi.thermal.tz%d._CRT</var></dt> 
<dd>Temperature to start critical shutdown (S5). This value can be overridden by the user.</dd> 
<dt><var>hw.acpi.thermal.tz%d._ACx</var></dt> 
<dd>Temperatures at which to switch to the corresponding active cooling level. The lower the _ACx value, the higher the cooling power.</dd>
</dl>
<p>All temperatures are printed in Celsius. Values can be set in Celsius (by providing a trailing &quot;C&quot;) or Kelvin (by leaving off any trailing letter). When setting a value by <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8), do not specify a trailing decimal (i.e., 90C instead of 90.0C).</p> <h2>NOTIFIES</h2>
<p>Notifies are passed to userland via devd(8). See /etc/devd.conf and devd.conf(5) for examples. The <code>acpi_thermal</code> driver sends events with the following attributes:</p>

<dl> 
<dt>system</dt> 
<dd><code>ACPI</code></dd> 
<dt>subsystem</dt> 
<dd><code>Thermal</code></dd> 
<dt>type</dt> 
<dd>The fully qualified thermal zone object path as in the ASL.</dd> 
<dt>notify</dt> 
<dd>An integer designating the event:  <dl> 
<dt><code>0x80</code></dt> 
<dd>Current temperature has changed.</dd> 
<dt><code>0x81</code></dt> 
<dd>One or more trip points (_ACx, _PSV) have changed.</dd> 
<dt><code>0x82</code></dt> 
<dd>One or more device lists (_ALx, _PSL, _TZD) have changed.</dd> 
<dt><code>0xcc</code></dt> 
<dd>Non-standard notify that the system will shutdown if the temperature stays above _CRT or _HOT for one more poll cycle.</dd> </dl> </dd>
</dl> <h2>SEE ALSO</h2>
<p>acpi(4), cpufreq(4), acpidump(8)</p> <h2>AUTHORS</h2>
<p>Michael Smith</p>
<p>This manual page was written by Takanori Watanabe.</p>
